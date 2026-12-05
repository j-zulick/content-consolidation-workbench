import json
import unittest
from pathlib import Path

from demo import evaluate


class DemoTest(unittest.TestCase):
    def test_original_cases_and_negative_control(self):
        data = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8"))
        result = evaluate(data)
        assert [item["decision"] for item in result["drafts"]] == [
            "revise_missing_fact", "ready_for_review", "keep_separate", "hold_source_evidence",
        ]
        assert result["drafts"][0]["facts"][0]["source_id"] == "install"
        data["drafts"][1]["required"][0]["quote"] = ""
        assert evaluate(data)["drafts"][1]["decision"] == "hold_source_evidence"
