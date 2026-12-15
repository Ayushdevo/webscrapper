import csv
import tempfile
import unittest
from pathlib import Path
from script import Exporter

class CSVFormulaTest(unittest.TestCase):
    def test_scraped_keys_and_values_remain_literal(self):
        with tempfile.TemporaryDirectory() as directory:
            for payload in ["=1+1", "+1+1", "-1+1", "@SUM(A1)", " \t=1", "\u200b=1", "\ufeff\t+1"]:
                path = Exporter(directory).to_csv({payload: payload}, "https://example.com", "meta")
                with open(path, newline="", encoding="utf-8") as handle:
                    row = list(csv.DictReader(handle))[0]
                self.assertEqual(row, {"key": "'" + payload, "value": "'" + payload})
    def test_normal_text_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Exporter(directory).to_csv({"title": "ordinary text"}, "https://example.com", "meta")
            with open(path, newline="", encoding="utf-8") as handle:
                self.assertEqual(list(csv.DictReader(handle)), [{"key": "title", "value": "ordinary text"}])
