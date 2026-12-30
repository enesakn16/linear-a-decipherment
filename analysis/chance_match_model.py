"""Illustrative uniform-consonant model, not an empirical language test."""
def expected_matches(n=655,m=1000,alphabet=20,length=3):
    return n*m/alphabet**length
if __name__=="__main__":
    for k in range(2,6):
        print(k,expected_matches(length=k))
