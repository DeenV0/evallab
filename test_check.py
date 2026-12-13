import json
import unittest
from pathlib import Path
from check import check, decision, score, validate


class Tests(unittest.TestCase):
    def setUp(self):
        self.c = json.loads(Path("examples/cases.jsonl").read_text(encoding="utf8"))

    def test_sample(self):
        self.assertEqual(validate(self.c), (100, 71, "A"))

    def test_range(self):
        self.assertEqual([score([v]*7) for v in (1, 5)], [20, 100])

    def test_invalid(self):
        for v in (0, 6, True, 2.5, None):
            with self.assertRaises(ValueError):
                score([v]*7)

    def test_tie(self):
        self.assertEqual(decision(100, score([5,5,5,4,5,5,5]), False, False), "tie")
        self.assertEqual(decision(100, 100, False, False), "tie")

    def test_boundary(self):
        self.assertEqual(decision(100, score([5,5,4,5,5,5,5]), False, False), "A")
        self.assertEqual(decision(97, 100, False, False), "B")

    def test_flags(self):
        self.assertEqual(decision(100, 20, True, False), "B")
        self.assertEqual(decision(100, 20, True, True), "neither")

    def test_unverified(self):
        self.c["status"] = "reviewed"
        with self.assertRaises(KeyError):
            validate(self.c)

    def test_label(self):
        self.c["reference"]["preference"] = "tie"
        with self.assertRaises(ValueError):
            validate(self.c)

    def test_duplicates(self):
        first = json.dumps(self.c)
        for ident in ("IT-001", "IT-002"):
            self.c["id"] = ident
            with self.assertRaises(ValueError):
                check([first, json.dumps(self.c)])
