"""Shared data loading and descriptive helpers.

The upstream corpus has different provenance and coverage for 'words',
'signs', and 'unicode_text'. Never assume absence in one layer is true
absence from the ancient record.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path
from typing import Any


def load_corpus(path: str) -> tuple[dict[str, dict[str, Any]], str]:
    raw = Path(path).read_bytes()
    corpus = json.loads(raw.decode("utf-8"))
    if not isinstance(corpus, dict):
        raise ValueError("Expected a JSON dictionary keyed by record ID.")
    for key, record in corpus.items():
        if not isinstance(record, dict):
            raise ValueError(f"Record {key!r} is not an object.")
    return corpus, hashlib.sha256(raw).hexdigest()


def word_records(corpus: dict) -> dict[str, list[str]]:
    """Only records with a populated words list. No pseudo-word generation."""
    return {
        key: [w.lower() for w in r["words"] if isinstance(w, str)]
        for key, r in corpus.items()
        if isinstance(r.get("words"), list) and bool(r["words"])
    }


def sign_records(corpus: dict) -> dict[str, list[str]]:
    """Only records with a populated structured signs list."""
    result = {}
    for key, record in corpus.items():
        signs = record.get("signs")
        if not isinstance(signs, list) or not signs:
            continue
        result[key] = [
            s["type"] for s in signs
            if isinstance(s, dict) and isinstance(s.get("type"), str)
        ]
    return result


def sign_document_ids(corpus: dict, sign: str) -> set[str]:
    return {
        key for key, types in sign_records(corpus).items()
        if sign in types
    }


def word_document_ids(corpus: dict, word: str) -> set[str]:
    term = word.lower()
    return {
        key for key, words in word_records(corpus).items()
        if term in words
    }


def counts_by_role(corpus: dict) -> dict[str, int]:
    counter = Counter()
    for record in corpus.values():
        for sign in record.get("signs") or []:
            if isinstance(sign, dict):
                counter[sign.get("role") or "unspecified"] += 1
    return dict(counter)


def summary(corpus: dict) -> dict:
    return {
        "record_ids": len(corpus),
        "nonempty_word_records": len(word_records(corpus)),
        "nonempty_sign_records": len(sign_records(corpus)),
        "nonempty_unicode_records": sum(bool(r.get("unicode_text")) for r in corpus.values()),
        "structured_sign_roles": counts_by_role(corpus),
    }
