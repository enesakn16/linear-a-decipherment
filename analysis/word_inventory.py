#!/usr/bin/env python3
"""Descriptive frequency, ending and strict stem-plus-suffix statistics."""
import argparse
import json
from collections import Counter, defaultdict

from analysis.core import load_corpus, word_records


def inventory(corpus: dict, top: int = 30, ending: str = "") -> dict:
    wr = word_records(corpus)
    tokens = [word for words in wr.values() for word in words]
    frequency = Counter(tokens)
    distinct = set(frequency)
    strict_pairs = []
    for word in sorted(distinct):
        if "-" not in word:
            continue
        stem, last = word.rsplit("-", 1)
        if stem in distinct:
            strict_pairs.append({"stem": stem, "derived": word, "final_segment": last})
    suffix_types = Counter()
    suffix_tokens = Counter()
    for word, n in frequency.items():
        if "-" in word:
            end = word.rsplit("-", 1)[-1]
            suffix_types[end] += 1
            suffix_tokens[end] += n
    selected = sorted(w for w in distinct if w.endswith(ending)) if ending else []
    return {
        "records_with_words": len(wr),
        "word_tokens_in_available_word_lists": len(tokens),
        "distinct_word_strings": len(distinct),
        "top_word_forms": frequency.most_common(top),
        "final_segment_type_counts": suffix_types.most_common(top),
        "final_segment_token_counts": suffix_tokens.most_common(top),
        "exact_stem_plus_final_segment_pairs": strict_pairs,
        "ending_filter": ending or None,
        "ending_matches": selected,
        "warnings": [
            "Word lists cover only part of the merged corpus.",
            "Strings may include damage markers or uncertain readings.",
            "Exact string-prefix pairing alone does not establish morphology.",
            "No physical-object deduplication or multiple-testing correction.",
        ],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("corpus")
    ap.add_argument("--top", type=int, default=30)
    ap.add_argument("--ending", default="", help="Exact string ending, e.g. -ti")
    args = ap.parse_args()
    corpus, sha = load_corpus(args.corpus)
    print(json.dumps({"sha256": sha, **inventory(corpus, args.top, args.ending)},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
