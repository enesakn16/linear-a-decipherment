"""Independent audit utility for the local workbook. Requires openpyxl."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

def scan(path, signs):
    rows = list(load_workbook(path, read_only=True, data_only=True)["Kayıtlar"].values)[1:]
    raw = [r for r in rows if r[7]]
    tablets = [r for r in raw if str(r[2]).lower() == "tablet"]
    out = {"sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(),
           "rows": len(rows), "raw_rows": len(raw), "tablet_rows": len(tablets), "signs": {}}
    for sign in signs:
        docs, following, sites = [], Counter(), Counter()
        for r in raw:
            tokens = str(r[7]).split()
            hits = [i for i,t in enumerate(tokens) if t == sign]
            if hits:
                docs.append(str(r[0]))
                sites[str(r[1])] += len(hits)
                following.update(tokens[i+1] if i+1 < len(tokens) else "<END>" for i in hits)
        out["signs"][sign] = {"records": len(docs), "occurrences": sum(sites.values()),
                              "ids": docs, "sites": dict(sites), "following": dict(following)}
    return out

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("workbook")
    p.add_argument("signs", nargs="*", default=["A624","A334","A306","A301","AB118","AB164"])
    a = p.parse_args()
    print(json.dumps(scan(a.workbook, a.signs), indent=2, ensure_ascii=False))
