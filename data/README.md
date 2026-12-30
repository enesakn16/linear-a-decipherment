# Reproducing the corpus-based calculations

## Why `corpus.json` is not committed
The source is a merged work with **different licences per field and source**. The upstream [Navarre-AI/linear-a](https://github.com/Navarre-AI/linear-a) repository specifies CC BY 4.0 for some original material and CC BY-NC-SA 4.0 for SigLA-derived records; it also notes third-party lineara.xyz content with distinct redistribution limitations. A generic "MIT" or "public domain" label would be wrong.

Acquire a version **you are authorized to use** from the upstream provider, following its README/LICENSE/CREDITS. Place it locally at:

```
data/corpus.json
```

Do not commit the corpus or third-party PDF scans without verifying permissions. `.gitignore` excludes local datasets.

## Snapshot examined
Date: 2026-12-30
SHA-256: `fc13999aec5c2b8ce3bc73cdd6713e2bed2a7f8cb393ef82e2098135a1617500`
Dictionary keys: **1,884**
Nonempty `words` list: **695 records**
Nonempty `signs` list: **762 records**
Nonempty `unicode_text`: **1,709 records**

These are not all physical inscriptions. Data version changes, conflict management or deduplication will change counts. Compare the SHA before interpreting numbers.

## Local commands
```bash
python analysis/corpus_audit.py data/corpus.json
python analysis/word_inventory.py data/corpus.json --top 30
python analysis/sign_cooccurrence.py data/corpus.json A610 A618 A622
python analysis/tablet_inspector.py data/corpus.json "HT 13"
python -m unittest discover -s tests -v
```

All scripts use Python's standard library and write text / JSON on stdout, never overwrite source data.

## Fields and units of analysis
- `id`: record ID, not necessarily physical object ID.
- `parent_object`: when available, can help collapse multiple faces.
- `words`: editorial transliterations; incomplete coverage and editorial segmentation.
- `signs`: structured sign occurrences, primarily the SigLA subset.
- `unicode_text`: separate glyph stream; includes number/fraction glyphs, lacunae and line delimiters.
- `sources`: **provenance, not independent attestations**.

Treat all missing fields as missing, not absent. Never mix `signs` and `unicode_text` denominators in a single odds ratio.
