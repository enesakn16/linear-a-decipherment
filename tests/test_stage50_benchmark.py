import unittest
from collections import Counter
from analysis.stage50_benchmark import exact_words, rankings

class Stage50Tests(unittest.TestCase):
    def test_exact_case_and_dedup(self):
        rows = [("X","Site",None,None,"ku-ro • ku-ro • ki-ro",None,None,"ku ro KI ro")]
        sites, total, matched = exact_words(rows)
        self.assertEqual((total, matched), (2,1))
        self.assertEqual(sites["Site"], {("ku","ro")})

    def test_complete_ranking(self):
        train = {("a","ti"),("b","ro"),("c","ro")}
        base, local = rankings(("a","ti"),train,Counter(w[-1] for w in train))
        self.assertEqual(base, ["ro","ti"])
        self.assertEqual(local, ["ti","ro"])
