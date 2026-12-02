import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import chat_with_csv as m
class T(unittest.TestCase):
    def test_sum_filter(self):
        chat = m.CsvChat()
        chat.load("region,amount\nEU,10\nUS,5\nEU,2\n")
        got = chat.sum_where("amount", "region", "EU")
        self.assertEqual(got["total"], 12)
        self.assertEqual(len(got["rows"]), 2)
    def test_unknown_column(self):
        chat = m.CsvChat(); chat.load("region,amount\nEU,1\n")
        with self.assertRaises(ValueError):
            chat.sum_where("missing")
    def test_no_match(self):
        chat = m.CsvChat(); chat.load("region,amount\nEU,1\n")
        with self.assertRaises(LookupError):
            chat.sum_where("amount", "region", "US")
