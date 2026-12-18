"""Shared helper for the scripts in parameters/ and groups/.

Reads TITLE_API_KEY from the environment or from .env at the repo root.
"""
import argparse
import json
import os
import sys
import uuid
from datetime import date
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
BASE_URL = os.environ.get("TITLE_API_URL", "https://api.reach.dog").rstrip("/")
DEMO_TITLE = "Soy Wax Candle Cedar and Smoke 8 oz Amber Jar"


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


def post(path: str, body: dict) -> dict:
    """Send one request. Raises RuntimeError with the API's own error code."""
    response = requests.post(
        f"{BASE_URL}{path}",
        headers={"Authorization": f"Bearer {load_key()}", "Idempotency-Key": uuid.uuid4().hex},
        json=body,
        timeout=130,
    )
    try:
        answer = response.json()
    except ValueError:
        raise RuntimeError(f"{response.status_code}: the API did not return JSON") from None
    if response.status_code >= 400:
        raise RuntimeError(f"{response.status_code} {answer.get('code')}: {answer.get('message')} "
                           f"(request_id={answer.get('request_id')})")
    return answer


def match_title(title: str, parameters: list, **extra) -> dict:
    """Ask for fields about one product title."""
    return post("/v1/title-matches", {"title": title, "parameters": parameters, **extra})


def save_sample(kind: str, name: str, calls: list, output=None) -> None:
    """Write the exact requests and responses of a real run to samples/."""
    sample = {"recorded_on": date.today().isoformat(), "calls": calls}
    if output is not None:
        sample["output"] = output
    path = HERE / "samples" / kind / f"{name}.json"
    path.write_text(json.dumps(sample, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {path.relative_to(HERE)}", file=sys.stderr)


def run_title_parameter(name: str, about: str) -> None:
    """Command line for a script that asks for a single title parameter."""
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=about)
    parser.add_argument("title", nargs="?", default=DEMO_TITLE, help="product title")
    parser.add_argument("--save-sample", action="store_true", help="also write the run to samples/")
    args = parser.parse_args()
    request = {"title": args.title, "parameters": [name]}
    response = match_title(**request)
    print(json.dumps(response, indent=2, ensure_ascii=False))
    if args.save_sample:
        save_sample("parameters", name, [{"path": "/v1/title-matches", "request": request, "response": response}])
