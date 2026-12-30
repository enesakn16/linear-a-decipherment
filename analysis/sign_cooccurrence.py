#!/usr/bin/env python3
"""Structured-sign document incidence, Jaccard and cautious word association.

All observed sign sets come ONLY from the 'signs' layer.
No signless record is silently counted as a non-occurrence.
"""
import argparse
import itertools
import json

from analysis.core import load_corpus, sign_records, word_records


def analyze(corpus: dict, signs: list[str], word: str | None = None) -> dict:
    if len(signs) < 2:
        raise ValueError("Provide at least two sign codes.")
    sr = sign_records(corpus)
    population = set(sr)
    sets = {s: {rid for rid, ss in sr.items() if s in ss} for s in signs}
    pairs = []
    for a, b in itertools.combinations(signs, 2):
        common = sets[a] & sets[b]
        union = sets[a] | sets[b]
        pairs.append({
            "sign_a": a,
            "sign_b": b,
            "shared_record_ids": sorted(common),
            "shared_n": len(common),
            "union_n": len(union),
            "jaccard": (len(common) / len(union)) if union else None,
        })
    all_common = set.intersection(*(sets[s] for s in signs))
    result = {
        "population": "records with nonempty structured signs field",
        "eligible_records": len(population),
        "sign_document_counts": {s: len(sets[s]) for s in signs},
        "sign_occurrence_counts": {
            s: sum(item == s for ss in sr.values() for item in ss)
            for s in signs
        },
        "pairs": pairs,
        "all_signs_shared_record_ids": sorted(all_common),
        "all_signs_shared_n": len(all_common),
        "warnings": [
            "No physical-object deduplication or matching by site/period.",
            "Only the structured signs layer; Unicode glyph results may differ.",
            "Cooccurrence is not semantic identity, causation or an etymology.",
        ],
    }
    if word is not None:
        wr = word_records(corpus)
        eligible = population & set(wr)
        with_word = {rid for rid in eligible if word.lower() in wr[rid]}
        result["word_association"] = {
            "word": word.lower(),
            "eligible_records_with_both_layers": len(eligible),
            "records_with_word": len(with_word),
            "signs": {}
        }
        for s in signs:
            have_sign = sets[s] & eligible
            result["word_association"]["signs"][s] = {
                "sign_and_word": len(have_sign & with_word),
                "sign_without_word": len(have_sign - with_word),
                "word_without_sign": len(with_word - have_sign),
                "neither": len(eligible - have_sign - with_word),
                "shared_record_ids": sorted(have_sign & with_word),
            }
    return result


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("corpus")
    p.add_argument("signs", nargs="+", help="e.g. A610 A618 A622")
    p.add_argument("--word", default=None, help="e.g. ki-ro; restrict to records with words and signs")
    args = p.parse_args()
    corpus, sha = load_corpus(args.corpus)
    print(json.dumps({"sha256": sha, **analyze(corpus, args.signs, args.word)},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
