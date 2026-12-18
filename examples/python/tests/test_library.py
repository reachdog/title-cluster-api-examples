"""Offline checks: every script has a recorded sample, and the sample matches it."""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import reachdog


class Samples(unittest.TestCase):
    def test_every_script_has_a_sample_and_is_listed(self):
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        for kind in ("parameters", "groups"):
            scripts = {p.stem for p in (HERE / kind).glob("*.py")}
            samples = {p.stem for p in (HERE / "samples" / kind).glob("*.json")}
            self.assertTrue(scripts)
            self.assertEqual(scripts, samples)
            for name in scripts:
                self.assertIn(f"({kind}/{name}.py)", readme)

    def test_responses_hold_exactly_the_requested_fields(self):
        for path in (HERE / "samples").glob("*/*.json"):
            for call in json.loads(path.read_text(encoding="utf-8"))["calls"]:
                with self.subTest(sample=path.name):
                    self.assertEqual(set(call["request"]["parameters"]), set(call["response"]))

    def test_parameter_sample_asks_for_its_own_field(self):
        for path in (HERE / "samples" / "parameters").glob("*.json"):
            calls = json.loads(path.read_text(encoding="utf-8"))["calls"]
            self.assertEqual([path.stem.removesuffix("_research")], calls[-1]["request"]["parameters"])

    def test_no_real_store_is_named(self):
        for path in (HERE / "samples").glob("*/*.json"):
            for call in json.loads(path.read_text(encoding="utf-8"))["calls"]:
                answer = call["response"]
                rows = list(answer.get("comparable_listings") or [])
                rows += (answer.get("merchant_type_assortment") or {}).get("sample", [])
                rows += [{"label": cluster["label"]} for cluster in
                         (answer.get("intent_dimension_profile") or {}).get("top_clusters", [])]
                for row in rows:
                    for field in {"id", "title", "merchant_id", "url", "domain", "label"} & set(row):
                        with self.subTest(sample=path.name, field=field):
                            self.assertIn(row[field], ("hidden", None))


class Helpers(unittest.TestCase):
    def test_long_lists_are_cut_and_counted(self):
        cut = {}
        self.assertEqual(reachdog.shorten({"a": list(range(25)), "b": [1]}, "", cut),
                         {"a": list(range(10)), "b": [1]})
        self.assertEqual(cut, {"a": 25})

    def test_catalog_stops_when_the_quote_is_refused(self):
        quote = mock.Mock()
        quote.json.return_value = {"id": "b", "billing": {"quote": {}, "acceptance": "x"}}
        with mock.patch.object(reachdog, "send", return_value=quote) as send:
            with self.assertRaises(SystemExit):
                reachdog.Run().catalog(["x"], ["catalog_groups"], accept=lambda quote: False)
        send.assert_called_once()


class Errors(unittest.TestCase):
    @mock.patch.dict("os.environ", {"TITLE_API_KEY": "test"})
    def test_api_error_code_is_raised(self):
        reply = mock.Mock(status_code=422)
        reply.json.return_value = {"code": "unknown_parameter", "message": "no", "request_id": "r"}
        with mock.patch.object(reachdog.requests, "request", return_value=reply):
            with self.assertRaisesRegex(RuntimeError, "422 unknown_parameter"):
                reachdog.match_title("x", ["nope"])


if __name__ == "__main__":
    unittest.main()
