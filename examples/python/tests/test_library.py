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
            self.assertEqual([path.stem], calls[-1]["request"]["parameters"])


class Errors(unittest.TestCase):
    @mock.patch.dict("os.environ", {"TITLE_API_KEY": "test"})
    def test_api_error_code_is_raised(self):
        reply = mock.Mock(status_code=422)
        reply.json.return_value = {"code": "unknown_parameter", "message": "no", "request_id": "r"}
        with mock.patch.object(reachdog.requests, "post", return_value=reply):
            with self.assertRaisesRegex(RuntimeError, "422 unknown_parameter"):
                reachdog.match_title("x", ["nope"])


if __name__ == "__main__":
    unittest.main()
