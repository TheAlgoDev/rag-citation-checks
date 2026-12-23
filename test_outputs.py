import json
import unittest
from pathlib import Path

import csv


class OutputTests(unittest.TestCase):
    def test_saved_results(self):
        expected = Path("expected")
        actual = Path("actual")
        self.assertTrue((expected / "summary.json").is_file())
        for path in expected.glob("*.json"):
            with self.subTest(file=path.name):
                self.assertEqual(json.loads(path.read_bytes()),
                                 json.loads((actual / path.name).read_bytes()))
        def report(folder):
            with (folder / "report.csv").open(encoding="utf-8", newline="") as stream:
                return list(csv.DictReader(stream))

        self.assertEqual(report(expected), report(actual))
