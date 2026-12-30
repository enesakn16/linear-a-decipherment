"""Stage 50 exact-layer audit and site-held-out final-sign baseline.
Usage: python analysis/stage50_benchmark.py /path/to/Linear_A_692.xlsx
Requires openpyxl. No corpus is distributed.
"""
import re, json, hashlib, sys
from collections import Counter, defaultdict
from pathlib import Path

SITES = ("Haghia Triada", "Khania", "Phaistos", "Zakros", "Knossos")

def exact_words(rows):
    sites = defaultdict(set)
    total = matched = 0
    for row in rows:
        signs = str(row[7] or "").split()
        words = {tuple(w.strip().lower().split("-"))
                 for w in str(row[4] or "").split(" • ")
                 if re.fullmatch(r"[a-z]+(?:-[a-z]+)+", w.strip(), re.I)}
        total += len(words)
        for word in words:
            if any(tuple(signs[i:i+len(word)]) == word
                   for i in range(len(signs)-len(word)+1)):
                matched += 1
                sites[row[1]].add(word)
    return sites, total, matched

def rankings(word, train, counts):
    base = sorted(counts, key=lambda s: (-counts[s], s))
    local = Counter()
    for n in range(1, len(word)):
        q = Counter(t[-1] for t in train
                    if t[:-1][-n:] == word[:-1][-n:])
        local = q or local
    return base, sorted(counts, key=lambda s: (-local[s], -counts[s], s))

def benchmark(sites):
    results = {}
    for site in SITES:
        train = set().union(*(v for k,v in sites.items() if k != site))
        test = sites[site] - train
        counts = Counter(w[-1] for w in train)
        a = b = c = 0
        for w in test:
            base, rank = rankings(w, train, counts)
            a += w[-1] == base[0]
            b += w[-1] == rank[0]
            c += w[-1] in rank[:3]
        results[site] = dict(train=len(train), test=len(test),
                             M0_top1=a, M1_top1=b, M1_top3=c)
    return results

def main(path):
    import openpyxl
    rows = list(openpyxl.load_workbook(path, read_only=True)["Kayıtlar"].values)[1:]
    sites, total, matched = exact_words(rows)
    print(json.dumps(dict(sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
        records=len(rows), relations=total, exact=matched,
        types=len(set().union(*sites.values())), sites=benchmark(sites)), indent=2))

if __name__ == "__main__":
    main(sys.argv[1])
