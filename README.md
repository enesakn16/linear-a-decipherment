# Linear A Decipherment — Open Research Notebook

**A reproducible, hypothesis-driven investigation of Linear A, Minoan administration, and Aegean scripts.**

> **Research status: exploratory / not deciphered.** This project does **not** claim to have deciphered Linear A. It distinguishes attested inscriptions, conventional sign readings, independent computational observations, and speculative linguistic interpretations.

## What this repository contains

This project documents a cumulative research dialogue through **30 December 2026** and turns it into an auditable, English-language working archive. Its main threads are:

1. **Corpus provenance and validation:** 1,884 JSON records are *records*, not 1,884 independent inscriptions; duplicated faces, joined tablets, variant encodings and conflicting source layers matter.
2. **Accounting:** `KU-RO` (total), `PO-TO-KU-RO` (aggregate total) and the contested use of `KI-RO` (shortfall, obligation or remainder).
3. **Numerals and fractions:** explicit arithmetic tests rather than assuming any uncertain fractional reading.
4. **Administrative formulae and morphology:** word-final `-TI`, `-NA`, `-RE`; prefix `I-`; ritual sequences with `*301`, none of which is automatically a grammatical morpheme.
5. **Commodities:** wine, olives and oil, grain, spices, wool, textiles and containers; distinguished from the unknown Minoan **spoken names** for those commodities.
6. **Compound signs:** A500–A699, especially `A608`, `A610`, `A618`, `A619`, `A620`, `A622`, `A646` and the proposed oil-series correspondences.
7. **Falsifiable hypotheses:** `OLE+KI` versus `KI-RO`, oil-subcategory quantities, `MA-RU` as a wool-related reading, `KU-MI-NA` as a cumin candidate, and alternative readings of `*56`.

## Start here

| Document | Purpose |
| --- | --- |
| [Research methodology](research/00_methodology.md) | Levels of evidence, controls, and failure modes |
| [Corpus validation](research/01_corpus_validation.md) | Provenance, sample bias, and layer conflicts |
| [Accounting](research/02_accounting.md) | `KU-RO`, `KI-RO`, sample tablets |
| [Fractions](research/03_fractions.md) | Numerical uncertainty and worked tests |
| [Morphology](research/04_morphology.md) | Suffix and sequence hypotheses |
| [Ritual texts](research/05_ritual_formulae.md) | `*301` formulaic sequences |
| [Places and names](research/06_toponyms_persons.md) | Onomastics and geographic comparisons |
| [Food and containers](research/07_commodities.md) | Wine, plants, spices, vessels |
| [Wool and textiles](research/08_textiles.md) | `MA-RU`, monograms, textile markers |
| [Oil classification](research/09_oil_compounds.md) | A610/A618/A622 and the `KI` proposal |
| [Unknown signs](research/10_undecided_signs.md) | `*56`, `*79`, `*301`, `*308` |
| [Hypothesis register](findings/hypotheses.md) | Predictions, falsifiers, status |
| [Corrections & limitations](findings/corrections.md) | Explicitly retracts overly strong past claims |
| [Reproduction](data/README.md) | Obtain upstream source legally; rerun scripts |
| [Research timeline](research/11_research_timeline.md) | Chronological account of the full research process |
| [Next experiments](research/12_next_experiments.md) | Prioritized falsification and verification tasks |
| [Negative results](research/13_negative_results.md) | Confirmed failures and superseded counts |
| [Snapshot metrics](results/snapshot_2026-12-30.json) | Machine-readable audit of the examined dataset |
| [Research dictionary](data/research_dictionary.csv) | Structured word and sign candidates |
| [Bibliography](references/bibliography.md) | Scholarly and corpus references |

## Reproducing the analysis

Use Python 3.10+; the scripts use the standard library only. **The third-party corpus is not redistributed here pending a per-source licence audit.** Obtain the version you are allowed to use from its primary provider and put it at `data/corpus.json`.

```bash
python analysis/corpus_audit.py data/corpus.json
python analysis/word_inventory.py data/corpus.json
python analysis/sign_cooccurrence.py data/corpus.json A610 A618 A622
python analysis/tablet_inspector.py data/corpus.json "HT 104"
python -m unittest discover -s tests -v
```

The corpus used in our exploratory work contained **1,884 records**, **695 nonempty word-list records**, **762 sign-list records**, and **1,709 nonempty Unicode-text records**. These are layer-specific *counts*, not a quantity of independently read texts. Exact results should be recalculated for the uploaded file; see the provenance document and reproducible scripts.

## Scientific cautions

- Conventional Linear A syllabic transliteration borrows many sign values from Linear B; this does not imply that Linear A is Greek.
- A known commodity logogram does not tell us the Minoan word for that product.
- `KA+PO` and `KA-PO` must not be assumed identical; graphic arrangement matters.
- Coincidence, selection bias, document-face duplication, incomplete epigraphy, ambiguous Unicode glyphs, and hypothesized fractional values can all create spurious results.
- No speculative etymology is presented as an accepted translation.

## Source and licensing

**Corpus provenance:** M. Navarre, [`Navarre-AI/linear-a`](https://github.com/Navarre-AI/linear-a), with its own per-file source and licensing rules. The source repository documents a **CC BY / CC BY-NC-SA split** for different material and describes data corrections and withdrawn findings. We do **not** sublicense those underlying data as our own. SigLA (Salgarella & Castellan), GORILA (Godart & Olivier), and other scholarly editions retain their original attribution and rights. For exact terms, consult upstream `LICENSE` and `CREDITS.md`.

The English analyses, hypothesis tables and original Python code in this repository are newly authored for this project. No third-party facsimiles or publisher PDFs are redistributed.

## Credit and scope

Research coordination: [Enes](https://github.com/enesakn16). Research documentation, exploratory computation and editorial assistance: OpenAI ChatGPT. Any substantive interpretation requires independent epigraphic and linguistic peer review.

**Version:** preliminary research archive, 2026-12-30. **Not a scholarly publication or a decipherment announcement.**

## Stage 25 continuation (v0.2.0 research milestone)

Stages 16–24 are archived in [administrative grammar](research/14_administrative_grammar.md), [ritual syntax](research/15_ritual_syntax.md), [morphology](research/16_morphological_screening.md), [QE analysis](research/17_qe_particle_analysis.md), and [language comparison](research/18_language_family_comparison.md). See the [audit and limitations](findings/stages_16_25_audit.md) and [reported counts](results/stages_22_23_reported.json). New scripts reproduce aggregate arithmetic and provide a generic word-list screen; the original Excel extraction has not been independently rerun in this update.

## Stage 30 continuation (v0.3.0 research milestone)

[Catalogue independence](research/19_catalogue_independence.md), [Kober paradigms](research/20_kober_paradigms.md), [contextual accounting](research/21_contextual_accounting.md), [phonetic candidates](research/22_phonetic_candidates.md), [audit](findings/stages_26_30_audit.md), and [machine-readable results](results/stage_30_audit.json). Eight word-list metrics independently reproduced from the local XLSX. The original Monte Carlo and object grouping were not reproduced. Optional XLSX adapter requires openpyxl; the core scanner uses only the standard library. No new decipherment claimed.

```bash
python analysis/excel_word_export.py /path/to/Linear_A_692.xlsx > words.txt
python analysis/kober_scan.py words.txt
python -m unittest discover -s tests -v
```

## Stage 35 — v0.4.0 research milestone

[Layer alignment](research/23_layer_alignment.md), [conditional morphology](research/24_conditional_morphology.md), [accounting controls](research/25_accounting_controls.md), [cross-script anchors](research/26_cross_script_anchors.md), [audit](findings/stages_31_35_audit.md), [results](results/stage_35_audit.json). Stage 35 corrected a vocabulary insertion bug: five observed internal RU/RO or RE/RO pairs, not twelve. Historical simulations and nested accounting tests are explicitly marked as not independently reproduced. No new phonetic value claimed.

Run the corrected scanner with `python analysis/final_vowel_pairs.py words.txt`.

## Stage 50 — v0.5.0 research milestone

[Stages 36–49 archive](research/27_stages_36_49.md), [audit](findings/stages_36_50_audit.md), [recomputed results](results/stage_50_audit.json), [verified references](references/stage50_verified_sources.md). Exact-layer audit and two prediction baselines rerun; other historical experiments remain explicitly provisional. No decipherment or academic superiority claimed.

```bash
python analysis/stage50_benchmark.py /path/to/Linear_A_692.xlsx
python -m unittest discover -s tests -v
```
The optional workbook adapter requires openpyxl. Raw corpus not included. v0.5.0 is a research milestone, not a tagged release.

## Post-stage-50 archive — v0.9.0 research milestone

[Research archive](research/28_post_stage50_archive.md) · [Evidence audit](findings/post_stage50_audit.md) · [Reported metrics](results/post_stage50_reported.json). Retrospective reconstruction through approximately stage 90; not a fresh reproduction. No verified novel discovery. Next target: A624.

```bash
python analysis/post_stage50_sign_audit.py /path/to/Linear_A_692.xlsx A624 A334 A306
```
New audit utility is untested in this update. v0.9.0 is a documentation milestone, not a tagged release.

## Licensing of original material

Original software and tests: [GPL-3.0-only](https://www.gnu.org/licenses/gpl-3.0.txt). Original copyrightable research documentation and reports: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [LICENSE](LICENSE) for scope, attribution and third-party exclusions. Scientific facts and ancient inscriptions are not exclusively owned by this project. Third-party source licenses remain unchanged.
