#!/usr/bin/env python3
"""Print a tablet's provenance, words, structured signs and Unicode glyphs.

This is *not* a palaeographic substitute for a photographed original.
"""
import argparse
import json
import unicodedata

from analysis.core import load_corpus


def inspect(corpus: dict, tablet_id: str) -> dict:
    r = corpus.get(tablet_id)
    if r is None:
        raise KeyError(f"{tablet_id!r} not in corpus; check editorial siglum.")
    text = r.get("unicode_text") or ""
    chars = []
    for idx, glyph in enumerate(text):
        if glyph in ("\n", "\r", "\t"):
            continue
        try:
            numeric = unicodedata.numeric(glyph)
        except (TypeError, ValueError):
            numeric = None
        chars.append({
            "index": idx,
            "glyph": glyph,
            "unicode": f"U+{ord(glyph):04X}",
            "unicode_name": unicodedata.name(glyph, "UNKNOWN"),
            "unicode_numeric_value": numeric,
        })
    return {
        "id": tablet_id,
        "sources": r.get("sources"),
        "site": r.get("site"),
        "period": r.get("period"),
        "museum_inventory": r.get("museum_inventory"),
        "parent_object": r.get("parent_object"),
        "gorila_ref": r.get("gorila_ref"),
        "glyph_layer": r.get("glyph_layer"),
        "words": r.get("words"),
        "signs": r.get("signs"),
        "unicode_text": text,
        "unicode_characters_without_layout_spaces": chars,
        "conflicts": r.get("conflicts"),
        "warning": "Unicode numeric values reflect the Unicode character database, not established Linear A measurement units.",
    }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("corpus")
    p.add_argument("tablet_id")
    args = p.parse_args()
    corpus, sha = load_corpus(args.corpus)
    try:
        result = inspect(corpus, args.tablet_id)
    except KeyError as exc:
        p.error(str(exc))
    print(json.dumps({"sha256": sha, **result}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
