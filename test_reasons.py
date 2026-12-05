import copy
import json
import unittest
from pathlib import Path

from demo import evaluate

BASE = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8"))


def why(index, change=None):
    data = copy.deepcopy(BASE)
    if change:
        change(data["drafts"][index])
    return evaluate(data)["drafts"][index]["facts"][0]["why"]


class HoldReasons(unittest.TestCase):
    def test_each_hold_names_its_own_cause(self):
        self.assertIn("No source with ID 'other'", why(3))
        self.assertIn("not one of this draft's selected sources", why(1, lambda d: d.update(source_ids=["mount"])))
        self.assertIn("does not contain this exact quote", why(1, lambda d: d["required"][0].update(source_id="mount") or d.update(source_ids=["install", "mount"])))
        self.assertIn("quote is empty", why(1, lambda d: d["required"][0].update(quote=" ")))

    def test_kept_and_dropped_facts_say_so(self):
        self.assertIn("drops this quote from 'install'", why(0))
        self.assertIn("keeps the exact quote from 'install'", why(1))


if __name__ == "__main__":
    unittest.main()
