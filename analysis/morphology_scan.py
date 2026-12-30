"""Screen a local UTF-8 one-word-per-line export; not an Excel parser."""
import re
import sys
from collections import Counter
def scan(lines):
    tokens=[w.strip().upper() for w in lines]
    tokens=[w for w in tokens if re.fullmatch(r"[A-Z]+(?:-[A-Z]+)+",w)]
    types=set(tokens)
    totals=Counter()
    pairs={}
    for w in sorted(types):
        base, suffix=w.rsplit("-",1)
        totals[suffix]+=1
        if base in types:
            pairs.setdefault(suffix,[]).append((base,w))
    return len(tokens),len(types),totals,pairs
if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f:
        n,t,totals,pairs=scan(f)
    print("tokens",n,"types",t)
    for s in sorted(totals):
        print(s,totals[s],len(pairs.get(s,[])),pairs.get(s,[]))
