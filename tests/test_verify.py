"""Run from the repository root:  python3 -m unittest discover -s tests"""
import copy, json, os, sys, unittest
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "verifier"))
from verify_record import verify

with open(os.path.join(ROOT, "examples", "example-record.json"), encoding="utf-8") as fh:
    GOOD = json.load(fh)


class T(unittest.TestCase):
    def test_good_record_passes(self):
        self.assertEqual(verify(GOOD), [])

    def test_changed_value_is_detected(self):
        r = copy.deepcopy(GOOD); r["history"][1]["data"]["reason"] = "something else"
        self.assertTrue(verify(r))

    def test_removed_entry_is_detected(self):
        r = copy.deepcopy(GOOD); del r["history"][1]
        self.assertTrue(verify(r))

    def test_removed_last_entry_is_detected(self):
        r = copy.deepcopy(GOOD); r["history"].pop()
        self.assertTrue(any("head_hash" in p for p in verify(r)))

    def test_reordered_entries_are_detected(self):
        r = copy.deepcopy(GOOD); r["history"][0], r["history"][1] = r["history"][1], r["history"][0]
        self.assertTrue(verify(r))

    def test_empty_or_wrong_input(self):
        self.assertTrue(verify({}))
        self.assertTrue(verify([]))
        self.assertTrue(verify({"record_version": "0.1", "history": []}))


if __name__ == "__main__":
    unittest.main()
