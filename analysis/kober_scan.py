"""Reproduce stage-30 string-pattern audit from a local word-list export."""
import re
import itertools
from collections import defaultdict, Counter

def scan(words):
    tokens = [w.strip().upper() for w in words]
    tokens = [w for w in tokens if re.fullmatch(r"[A-Z]+(?:-[A-Z]+)+", w)]
    types = set(tokens)
    groups = defaultdict(set)
    for w in types:
        base, ending = w.rsplit("-", 1)
        if "-" in base:
            groups[base].add(ending)
    multi = {b:s for b,s in groups.items() if len(s)>1}
    pairs = Counter(p for s in multi.values() for p in itertools.combinations(sorted(s),2))
    return dict(tokens=len(tokens), types=len(types), prefixes=len(groups),
                multi_prefixes=len(multi), standalone_multi=sum(b in types for b in multi),
                ending_pairs=sum(pairs.values()),
                repeated_pairs={"+".join(p):n for p,n in sorted(pairs.items()) if n>1})

if __name__ == "__main__":
    import sys, json
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(scan(f), indent=2))
