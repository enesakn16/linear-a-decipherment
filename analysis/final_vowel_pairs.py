"""Observed-only final syllable comparisons; no insertion on lookup."""
import re
def scan(words):
    vocab=frozenset(w.strip().upper() for w in words if re.fullmatch(r"[A-Z]+(?:-[A-Z]+)+",w.strip().upper()))
    result={}
    for ending in ("RU","RE"):
        forms=sorted(w for w in vocab if w.endswith("-"+ending))
        result[ending]={"types":len(forms),"pairs":[[w,w[:-2]+"RO"] for w in forms if w[:-2]+"RO" in vocab]}
    return result
if __name__=="__main__":
    import sys,json
    with open(sys.argv[1],encoding="utf-8") as f:
        print(json.dumps(scan(f),indent=2))
