import unittest
from analysis.kober_scan import scan

class KoberTests(unittest.TestCase):
    def test_repeated_pair(self):
        r=scan(["TI-TI-KU","TI-TI-MA","KU-RU-KU","KU-RU-MA","TI-TI","*56","A"])
        self.assertEqual(r["types"],5)
        self.assertEqual(r["multi_prefixes"],2)
        self.assertEqual(r["standalone_multi"],1)
        self.assertEqual(r["repeated_pairs"],{"KU+MA":2})
