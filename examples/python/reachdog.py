"""Shared helper for the scripts in parameters/ and groups/.

Reads TITLE_API_KEY from the environment or from .env at the repo root.
"""
import argparse
import csv
import json
import os
import sys
import time
import uuid
from datetime import date
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
BASE_URL = os.environ.get("TITLE_API_URL", "https://api.reach.dog").rstrip("/")
DEMO_TITLE = "Soy Wax Candle Cedar and Smoke 8 oz Amber Jar"
KEYWORD_TITLE = "Ultrasonic Essential Oil Diffuser Wood Grain 300 ml"
DEMO_CATALOG = HERE.parents[1] / "workflows" / "demo" / "demo-catalog-hearth-and-wick.csv"
SAMPLE_ROWS = 10
# Real stores and their listings: never written to a sample file.
MERCHANT_FIELDS = {"comparable_listings": {"id", "title", "merchant_id", "url"},
                   "merchant_type_assortment": {"id", "domain"},
                   "intent_dimension_profile": {"label"}}


# Requests ------------------------------------------------------------------

def load_key() -> str:
    key = os.environ.get("TITLE_API_KEY", "").strip()
    if key:
        return key
    env = HERE.parents[1] / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.startswith("TITLE_API_KEY="):
                key = line.split("=", 1)[1].strip()
                if key:
                    return key
    sys.exit("Set TITLE_API_KEY in your environment or in a .env file at the repo root.")


def send(method: str, path: str, **options) -> requests.Response:
    """Send one request. Raises RuntimeError with the API's own error code."""
    headers = {"Authorization": f"Bearer {load_key()}"}
    if method == "POST":
        headers["Idempotency-Key"] = uuid.uuid4().hex
    response = requests.request(method, f"{BASE_URL}{path}", headers=headers, timeout=130, **options)
    if response.status_code >= 400:
        try:
            error = response.json()
        except ValueError:
            error = {}
        raise RuntimeError(f"{response.status_code} {error.get('code')}: {error.get('message')} "
                           f"(request_id={error.get('request_id')})")
    return response


class Run:
    """Sends requests and remembers them, so a script can save its sample."""

    def __init__(self):
        self.calls = []

    def post(self, path: str, body: dict) -> dict:
        response = send("POST", path, json=body)
        answer = response.json()
        self.result_id = response.headers.get("X-Result-ID")
        self.calls.append({"path": path, "request": body, "response": answer})
        return answer

    def title(self, title: str, parameters: list, **extra) -> dict:
        """Ask for fields about one product title."""
        return self.post("/v1/title-matches", {"title": title, "parameters": parameters, **extra})

    def research(self, subject: dict, parameters: list, **extra) -> dict:
        """Ask about a market: a product type, category, brand, dimension or saved title result."""
        return self.post("/v1/market-research", {"subject": subject, "parameters": parameters, **extra})

    def content(self, result_id: str, parameters: list, channels: list) -> dict:
        """Write content from a saved title result."""
        source = {"subject": {"type": "title_result", "id": result_id}}
        return self.post("/v1/content-generations",
                         {"source": source, "parameters": parameters, "channels": channels})

    def catalog(self, titles: list, parameters: list, accept=None) -> dict:
        """Run a whole catalog: get a quote, accept it, wait, then read every result page."""
        records = [{"client_product_id": f"product-{n}", "title": t} for n, t in enumerate(titles, 1)]
        body = {"workflow": "catalog_local_v1", "records": records, "parameters": parameters}
        job = send("POST", "/v1/batches", json=body).json()
        path = f"/v1/batches/{job['id']}"
        if accept and not accept(job["billing"]["quote"]):
            sys.exit("Quote not accepted. Nothing was run.")
        send("POST", f"{path}/accept", json={"acceptance": job["billing"]["acceptance"]})
        while True:
            response = send("GET", path)
            job = response.json()
            if job["result_available"]:
                break
            if job.get("error") or job["status"] in ("failed", "cancelled", "expired"):
                raise RuntimeError(f"Catalog run {job['id']} ended as {job['status']}: {job.get('error')}")
            time.sleep(min(int(response.headers.get("Retry-After") or 5), 30))
        outputs, cursor = {}, None
        while True:
            page = send("GET", f"{path}/results",
                        params={"page_size": 100, **({"cursor": cursor} if cursor else {})}).json()
            for name, value in page["outputs"].items():
                if isinstance(value, list):
                    outputs.setdefault(name, []).extend(value)
                else:
                    outputs[name] = value
            if not page["has_more"]:
                break
            cursor = page["next_cursor"]
        self.calls.append({"path": "/v1/batches", "request": body, "response": outputs})
        return outputs


def match_title(title: str, parameters: list, **extra) -> dict:
    """Ask for fields about one product title."""
    return Run().title(title, parameters, **extra)


# Files ---------------------------------------------------------------------

def read_titles(path: Path) -> list:
    with path.open(encoding="utf-8-sig", newline="") as source:
        return [row["title"].strip() for row in csv.DictReader(source) if row["title"].strip()]


def write_csv(path: Path, rows: list) -> None:
    with path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, list(rows[0]) if rows else ["empty"])
        writer.writeheader()
        writer.writerows(rows)


def shorten(value, path: str, cut: dict):
    """Keep the first rows of long lists and note how many there were."""
    if isinstance(value, list):
        if len(value) > SAMPLE_ROWS:
            cut[path] = max(len(value), cut.get(path, 0))
        return [shorten(item, path + "[]", cut) for item in value[:SAMPLE_ROWS]]
    if isinstance(value, dict):
        return {k: shorten(v, f"{path}.{k}" if path else k, cut) for k, v in value.items()}
    return value


def hide_merchants(response: dict) -> dict:
    def hide(value, fields):
        if isinstance(value, list):
            return [hide(item, fields) for item in value]
        if isinstance(value, dict):
            return {k: "hidden" if k in fields and v is not None else hide(v, fields) for k, v in value.items()}
        return value
    return {k: hide(v, MERCHANT_FIELDS[k]) if k in MERCHANT_FIELDS else v for k, v in response.items()}


def save_sample(kind: str, name: str, calls: list, output=None) -> None:
    """Write the requests and responses of a real run to samples/."""
    saved = []
    for call in calls:
        cut = {}
        response = shorten(hide_merchants(call["response"]), "", cut)
        saved.append({**call, "response": response, **({"first_10_of": cut} if cut else {})})
    sample = {"recorded_on": date.today().isoformat(), "calls": saved}
    if output is not None:
        cut = {}
        sample["output"] = shorten(output, "output", cut)
        if cut:
            sample["first_10_of"] = cut
    path = HERE / "samples" / kind / f"{name}.json"
    path.write_text(json.dumps(sample, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {path.relative_to(HERE)}", file=sys.stderr)


# Command lines -------------------------------------------------------------

def arguments(about: str) -> argparse.ArgumentParser:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=about)
    parser.add_argument("--save-sample", action="store_true", help="also write the run to samples/")
    return parser


def finish_parameter(args, file: str, run: Run, answer: dict) -> None:
    print(json.dumps(answer, indent=2, ensure_ascii=False))
    if args.save_sample:
        save_sample("parameters", Path(file).stem, run.calls)


def finish_group(args, file: str, run: Run, rows: list) -> None:
    """Print the rows, write them as CSV and save the sample if asked."""
    for row in rows:
        print(" | ".join(str(value) for value in row.values()))
    write_csv(args.out, rows)
    print(f"\nWrote {args.out}")
    if args.save_sample:
        save_sample("groups", Path(file).stem, run.calls, rows)


def title_parameter(file: str, name: str, about: str, title: str = DEMO_TITLE, **extra) -> None:
    """Command line for one title field."""
    parser = arguments(about)
    parser.add_argument("title", nargs="?", default=title, help="product title")
    for option, default in extra.items():
        parser.add_argument("--" + option.replace("_", "-"), default=default)
    args, run = parser.parse_args(), Run()
    sent = {option: getattr(args, option) for option in extra}
    finish_parameter(args, file, run, run.title(args.title, [name], **sent))


def research_parameter(file: str, name: str, about: str, subject: dict, **extra) -> None:
    """Command line for one market research field."""
    parser = arguments(about)
    parser.add_argument("value", nargs="?", default=subject["value"], help="what to look up")
    parser.add_argument("--type", default=subject["type"],
                        choices=["product_type", "category", "brand", "dimension"])
    parser.add_argument("--dimension", default=subject.get("dimension"),
                        choices=["season", "demographic", "occasion", "use_case"],
                        help="needed with --type dimension")
    for option, default in extra.items():
        parser.add_argument("--" + option, default=default)
    args, run = parser.parse_args(), Run()
    asked = {"type": args.type, "value": args.value}
    if args.type == "dimension":
        asked["dimension"] = args.dimension
    sent = {option: getattr(args, option) for option in extra}
    finish_parameter(args, file, run, run.research(asked, [name], **sent))


def content_parameter(file: str, name: str, about: str, channels: list,
                      needs: str = "product_type", title: str = DEMO_TITLE) -> None:
    """Command line for one content field. Reads the title first, then writes from the saved result."""
    parser = arguments(about)
    parser.add_argument("title", nargs="?", default=title, help="product title")
    parser.add_argument("--channels", nargs="+", default=channels)
    args, run = parser.parse_args(), Run()
    run.title(args.title, [needs])
    finish_parameter(args, file, run, run.content(run.result_id, [name], args.channels))


def add_catalog_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--csv", type=Path, default=DEMO_CATALOG, help="catalog with a title column")
    parser.add_argument("--yes", action="store_true", help="accept the quote without asking")


def confirm_quote(args):
    """Show the server's quote and wait for a yes, unless --yes was given."""
    def accept(quote) -> bool:
        print(f"Quote: {json.dumps(quote)}", file=sys.stderr)
        return args.yes or input("Accept and run? [y/N] ").strip().lower() == "y"
    return accept


def catalog_parameter(file: str, name: str, about: str) -> None:
    """Command line for one catalog output."""
    parser = arguments(about)
    add_catalog_options(parser)
    args, run = parser.parse_args(), Run()
    finish_parameter(args, file, run,
                     run.catalog(read_titles(args.csv)[:500], [name], confirm_quote(args)))
