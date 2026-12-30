# Corpus structure, provenance and validation

## Material examined
A user-supplied JSON file was inspected locally on 2026-12-30. SHA-256 of the exact examined file:

`fc13999aec5c2b8ce3bc73cdd6713e2bed2a7f8cb393ef82e2098135a1617500`

The JSON is a dictionary keyed by inscription or face identifier. Direct inspection showed **1,884 record keys**; **695** records with nonempty `words` arrays; **762** with nonempty structured `signs` arrays; and **1,709** with nonempty `unicode_text` strings. These overlap and must not be added. The upstream [Navarre-AI/linear-a](https://github.com/Navarre-AI/linear-a) repository describes how the dataset combines source layers. That upstream project has specifically withdrawn unsupported historical results and corrected merged pseudo-words.

A record can represent a face, joined unit, alternative siglum, or other editorial record rather than an independently preserved object. The upstream documentation describes **1,665 physical-object groups** and **1,534 inscriptions in RILA Supplement 1**, not an equality between object and record counts. Verify on the exact release.

## The three layers
- `words`: a selective transliterated word list, often SigLA-derived; a word's spelling may contain unclassified or damaged positions.
- `signs`: a list of sign occurrences with `type`, `role`, `reading`, `certain`; only populated for part of the merged corpus.
- `unicode_text`: the transcription glyph stream, often from lineara.xyz; includes numerical characters, word dividers and damage placeholders.

A query for `type == 'A610'` is **not** identical to searching for the Unicode A610 character; they sample different layers. Counts must carry their provenance. The upstream documentation reports 4,936 structured sign occurrences, of which 3,287 are syllabograms, 1,175 logograms, 313 fractions, 100 erasures, and 61 transaction markers. Recount before reuse.

## Representative records actually inspected
| Record | Why important |
| --- | --- |
| HT 13 | Wine logogram, transaction TE, fractional quantities, KU-RO total |
| HT 104 | DA-KU-SE-NE-TI, I-DU-TI, PA-DA-SU-TI and KU-RO; exact fraction check |
| HT 117a | KI-RO section with ten unit entries and a KU-RO total |
| HT 28a | A610/A618/A622/A621 plus many other categories |
| HT 101 | Repeated A610/A618/A622 within one document |
| HT 91 | Multiple commodity types sharing the same fraction sign |
| TY 3a | Complex oil-related compound sign series |
| HT 33 | A646 attested in the same tablet as A305 and A537 |
| HT 31 | Container vocabulary candidates and large integer quantities |
| HT 123+124a | Joined olive / A308 / KI-RO accounting; do not treat its face records as independent |
| HT 34 | KI-RO and contested numeral or fraction placements |

## Concrete validation: HT 104
The record's words are `ta-pa`, `da-ku-se-ne-ti`, `i-du-ti`, `pa-da-su-ti`, `ku-ro`. The glyph stream shows three amount groups containing 45 plus a fractional sign, 20 plus a fractional sign, and 29. The conventional half-value assignment to the two J signs produces 45.5 + 20.5 + 29 = **95**, matching the written total. The match supports the arithmetic assignment **in this document** but is not a full language translation.

## Concrete validation: HT 13
The record's words are `ka-u-de-ta`, `re-za`, `te-tu`, `te-ki`, `ku-*79-ni`, `da-si-*118`, `i-du-ne-si`, `ku-ro`. The sign sequence contains an editorial A707 fraction near RE-ZA and TE-KI. One previously reported reconstruction used 5.5 + 56 + 27.5 + 18 + 19 + 5 = **131**, whereas the written total was reported as **130.5**. An alternative reading of the damaged component can remove the mismatch. **Do not call it a scribal error without inspecting the edited tablet.**

## Examples of dangerous equivalences
- `PH (?)31a` and `PH 31a` may be variant catalogue treatments of the same artifact. `KU-PA3-NU` versus `KU-*56-NU` must not be counted as evidence that the unknown sign has independently been deciphered.
- `HT 123+124a` and `HT 123a` are not independent corroborating inscriptions.
- The source's `linguistic_value` and `is_ethnographic` fields are not independent linguistic judgments.
- A Unicode codepoint can carry a sign designation while `signs` uses a more specific variant code.

## Data rights
The source project assigns different rights to original research material versus SigLA-derived fields; additionally some upstream glyph data have unclear redistribution licences. This repository therefore does not include the merged `corpus.json` file. Consult upstream [LICENSE](https://github.com/Navarre-AI/linear-a/blob/master/LICENSE) and [CREDITS](https://github.com/Navarre-AI/linear-a/blob/master/CREDITS.md) before distributing a derivative.

## Recommended quality gates
Validate dictionary keys and duplicate parent objects, distinguish joins, compare word/glyph layers, audit numeric adjacency, and preserve all conflicts. Automated analyses should report their population before drawing conclusions.
