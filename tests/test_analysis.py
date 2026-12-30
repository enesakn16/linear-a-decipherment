"""Tests on a synthetic corpus, with no third-party source-data dependency."""
import json
import tempfile
import unittest
from pathlib import Path

from analysis.core import load_corpus, summary
from analysis.word_inventory import inventory
from analysis.sign_cooccurrence import analyze
from analysis.accounting_tools import ht104_under_half_j, ht13_sensitivity


FIXTURE = {
    "X 1": {
        "words": ["ki-ro", "ku-ro", "pa"],
        "signs": [{"type": "A610", "role": "logogram"},
                  {"type": "A618", "role": "logogram"},
                  {"type": "AB04", "role": "transaction"}],
        "unicode_text": "𐘃",
    },
    "X 2": {
        "words": ["pa-ti", "pa", "ku-ro"],
        "signs": [{"type": "A610", "role": "logogram"}],
        "unicode_text": "",
    },
    "X 3": {
        "words": ["ki-ro", "na"],
        "signs": [{"type": "A618", "role": "logogram"}],
    },
    "X 4": {"unicode_text": "𐄇"},
}


class CorpusToolsTests(unittest.TestCase):
    def test_load_and_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.json"
            path.write_text(json.dumps(FIXTURE), encoding="utf-8")
            data, hashvalue = load_corpus(str(path))
            self.assertEqual(data, FIXTURE)
            self.assertEqual(len(hashvalue), 64)

    def test_layer_denominators(self):
        s = summary(FIXTURE)
        self.assertEqual(s["record_ids"], 4)
        self.assertEqual(s["nonempty_word_records"], 3)
        self.assertEqual(s["nonempty_sign_records"], 3)
        self.assertEqual(s["nonempty_unicode_records"], 2)

    def test_cooccurrence_and_contingency(self):
        result = analyze(FIXTURE, ["A610", "A618"], word="ki-ro")
        self.assertEqual(result["pairs"][0]["shared_record_ids"], ["X 1"])
        self.assertAlmostEqual(result["pairs"][0]["jaccard"], 1 / 3)
        self.assertEqual(result["word_association"]["eligible_records_with_both_layers"], 3)
        a610 = result["word_association"]["signs"]["A610"]
        self.assertEqual(
            (a610["sign_and_word"], a610["sign_without_word"],
             a610["word_without_sign"], a610["neither"]),
            (1, 1, 1, 0)
        )

    def test_strict_stems(self):
        v = inventory(FIXTURE)
        self.assertTrue(any(x["stem"] == "pa" and x["derived"] == "pa-ti"
                            for x in v["exact_stem_plus_final_segment_pairs"]))

    def test_fraction_examples(self):
        self.assertTrue(ht104_under_half_j()["matches"])
        rows = ht13_sensitivity()
        self.assertEqual(rows[0]["computed_sum"], "261/2")
        self.assertEqual(rows[-1]["computed_sum"], "131")


if __name__ == "__main__":
    unittest.main()
