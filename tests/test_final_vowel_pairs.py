import unittest
from analysis.final_vowel_pairs import scan
class FinalVowelTests(unittest.TestCase):
    def test_absent_counterpart_not_inserted(self):
        r=scan(["KI-RU","KI-RO","DI-DE-RU","KU-RE","KU-RO","NU-RE"])
        self.assertEqual(r["RU"],{"types":2,"pairs":[["KI-RU","KI-RO"]]})
        self.assertEqual(r["RE"],{"types":2,"pairs":[["KU-RE","KU-RO"]]})
