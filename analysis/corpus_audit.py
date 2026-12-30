#!/usr/bin/env python3
"""Audit a source JSON corpus without overwriting it."""
import argparse
import json
from collections import Counter

from analysis.core import load_corpus, summary


def report(path: str) -> dict:
    corpus, sha256 = load_corpus(path)
    output = {"sha256": sha256, **summary(corpus)}
    output["sites_by_record"] = dict(Counter(r.get("site") or "unspecified" for r in corpus.values()))
    output["source_memberships"] = dict(Counter(
        s for r in corpus.values() for s in r.get("sources", [])
    ))
    ids = Counter()
    for r in corpus.values():
        inv = r.get("museum_inventory")
        if inv and isinstance(inv, str) and inv.strip() not in ("—", "-"):
            ids[inv] += 1
    output["repeated_inventory_identifiers"] = {
        k: v for k, v in ids.items() if v > 1
    }
    output["joined_record_ids"] = [
        key for key, r in corpus.items()
        if ("+" in key or bool(r.get("join_of")))
    ]
    output["records_with_declared_conflicts"] = sum(
        bool(r.get("conflicts")) for r in corpus.values()
    )
    output["warnings"] = [
        "Counts are record-level, not distinct physical inscriptions.",
        "Source and word/glyph layers overlap; their totals are not additive.",
        "Repeated museum inventories are leads for review, not automatic duplicates.",
        "Do not redistribute upstream corpus without checking mixed-source licences.",
    ]
    return output


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("corpus", help="Path to licensed local corpus.json")
    args = ap.parse_args()
    print(json.dumps(report(args.corpus), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
