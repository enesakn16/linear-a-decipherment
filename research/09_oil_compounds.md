# A608–A623: possible olive-oil classification series

## The working identification
Previous research used conventional catalogues to classify A610 as OLE+U, A618 as OLE+KI and A622 as OLE+MI. The broader proposed family includes A608 (OLE+DI), A611 (OLE+QI), A619 (OLE+KI+U), A620 (OLE+KI+ME), A621 (OLE+TU), and other variants. **Exact composition must be checked against source sign tables**: a local numeric code and the modern syllabic gloss can differ across reference systems.

## Direct reinspection of the supplied JSON
A local check of the **structured `signs` layer** found:
- A610: **22 sign occurrences in 12 records**;
- A618: **20 occurrences in 15 records**;
- A622: **19 occurrences in 13 records**.

A previous **Unicode** report instead gave A610 23/13, A618 20/16, A622 20/14; these figures were drawn from a different layer and must never be called contradictory measurements of one population. The code provides reproducible same-layer pair and triple intersections.

### Key glyph-bearing documents
- `HT 28a`: A610, A618, A622, A621 as well as other signs.
- `HT 101`: repetitions of A610, A618, A622.
- `HT 91`: several commodity signs with the same fractional mark.
- `TY 3a`: A610, A618, A622, A619, A620 and others in one complex account.

In the UTF glyph stream of HT 28a, an initial selected set reads A610 2, A618 J, A622 1. Assuming J=1/2, that subseries yields **4:1:2** for U:KI:MI. In HT 101, a selected subseries reads 8:2:8, yielding **4:1:4**. The agreement for U:KI (4:1) is noteworthy but selection-dependent and not supported as universal; HT 91 contains equal fractional symbols in diverse categories, and source-unit questions remain.

## No proven 'premium oil'
An earlier statistical summary claimed lower quantities for MI than U/KI, based on means of selected integer-only values. Counts and selection rules were not completely archived; do not extrapolate "expensive oil" from smaller quantities. Mean estimates can be dominated by large entries and confounded by document function.

## KI as an abbreviation of KI-RO?
A possible semantic interpretation is that KI attached to OLE marks an *outstanding obligation*, in parallel with KI-RO. This is **a concrete falsifiable hypothesis, not an established reading**.

Predictions:
- KI-RO records should contain OLE+KI more often than matched records without KI-RO, if the accounting regime matches.
- Where KI-RO and OLE+KI occur together, quantities may form local reconciliation equations.
- The KI attachment should have an analogous administrative rather than varietal function on other commodities, unless KI is oil-specific.
- A compound A619=OLE+KI+U should be meaningful in a model where U and KI are compatible dimensions; this does not alone reveal which is semantic versus administrative.

Reject or suspend if cooccurrence fails under proper controls, or if unequivocal contexts demand mutually exclusive meanings.

## Sample interpretation table
| Claim | Current status |
| --- | --- |
| A610/A618/A622 have related administrative contexts | Supported in the merged structured data |
| They all denote olive oil categories | Catalogue-based working identification; inspect primary sign drawings |
| U:KI is universally 4:1 | Rejected as a general rule |
| MI is a costly/premium grade | Unverified speculation |
| KI means KI-RO abbreviated | Untested functional hypothesis |
| A619 combines two independent classifiers | Plausible, unproven |

## Statistical next steps
Run `analysis/sign_cooccurrence.py` for relevant codes. Join the results to `KI-RO` documents while deduplicating objects and tracking site/date. Never assume that raw records represent independent samples for a chi-squared or Fisher test.


## Controlled negative test — 2026-12-30
A **direct computation on the user-provided JSON snapshot** tested the proposed `KI-RO` ↔ `A618` (hypothesized OLE+KI) link. Restricting the population to records possessing **both nonempty `words` and nonempty structured `signs`**, there were **496 eligible records**. Among them:
- 14 had `A618`;
- 12 had the exact word `ki-ro`;
- **0 had both**;
- contingency table: sign+word 0, sign/no-word 14, word/no-sign 12, neither 470.

This **does not confirm** the proposed KI = KI-RO abbreviation. The expectation under complete independence is only 14×12/496 ≈ **0.339** joint records; zero shared records is thus not powerful evidence of incompatibility. Furthermore, face-level recording, variant codes, local administrative genres and the limited `words` subset could conceal more relevant links.

A recheck of structured sign cooccurrence (same snapshot) returned:
- A610: 22 sign occurrences / 12 records;
- A618: 20 / 15;
- A622: 19 / 13;
- A610∩A618 = **6** records; Jaccard **6/21 = 0.2857**;
- A610∩A622 = **7**; Jaccard **7/18 = 0.3889**;
- A618∩A622 = **8**; Jaccard **8/20 = 0.4000**;
- all three = **5** records: HT 101, HT 28a, HT 42+59, HT 91, TY 3a.

Earlier conversational figures such as 6 triple-overlap records or 7/8/9 structured pair counts came from mixed or inaccurate layers. Treat the figures above as the **verified structured-layer snapshot**, not universal Linear A census counts. See `results/snapshot_2026-12-30.json` and rerun the code.
