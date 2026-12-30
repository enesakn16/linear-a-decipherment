# Chronological research notebook: scope and development

This journal reconstructs the sequence of analyses explored during the project. It is an **editorial summary**, not an unaltered transcript or a timestamped laboratory notebook. Published claims below are not automatically confirmed.

## Stage 01 — Choosing an undeciphered script
Linear A was selected because its logo-syllabic system preserves administrative records with numerals, commodity symbols, formulaic ritual texts and limited comparison points with the deciphered Linear B writing system. The central distinction was established: recognizing a script sign and reading a language are different tasks.

## Stage 02 — Accounting equations
Investigation began with HT 13, KU-RO, KI-RO, and higher-order totals. KU-RO was examined using inventory rows and reported totals. A half-unit mismatch arose in a proposed HT 13 reconstruction, revealing how damaged fraction readings can invalidate a confident 'error' claim. HT 104 later provided a cleaner exact equation, 45.5+20.5+29=95.

## Stage 03 — Formulaic religious texts
Sequences in the A-TA-I-*301-WA-JA family and associated JA-SA-SA-RA-ME material were collected from prior transcriptions. The unknown *301 was subjected to possible phonetic substitutions such as DZU/DYO; none was verified. Prefix I- and suffix WA-JA were discussed as possible morphology. Inscription damage and cross-genre sampling constraints became apparent.

## Stage 04 — Chronological and comparative phonology
The phonetic assignments of signs shared with Linear B were compared against proper names and possible place names. PA-I-TO/Phaistos, SU-KI-RI-TA, and Dikte-like names featured. Weak identifications, notably KU-NI-SU = Knossos, were withdrawn. We explicitly separated conventional sign values from demonstrated linguistic cognates.

## Stage 05 — Olive and processed products
The joined HT 123+124 records were used to investigate OLIV, A308 and KI-RO, including a hypothesized olive-to-processed-commodity ratio of roughly four-to-one. This is not accepted as a real processing yield because signs, arithmetic placement and units were not independently verified. Alternatives include taxes, inventories and other products.

## Stage 06 — Fractions as linear constraints
Candidate values J=1/2, E=1/4, B=1/5, D=1/6, K=1/10, L2=1/20 were examined. A toy enumeration treated 15 manually chosen inequalities as if fractional signs had strict size ordering; its surviving H candidates depended on the unverified ordering rule. It was retained as a cautionary model exercise, not a decipherment.

## Stage 07 — KI-RO and administrative categories
HT 117a, HT 88, HT 94b, HT 9, HT 34 and HT 86a/95b were examined for missing/remainder/accounting contexts and recurring possible personal names. The coherent ten one-unit lines and KU-RO 10 in HT 117a were especially informative; they did not reveal the denotation of the entries.

## Stage 08 — Morphological candidate tests
Suffixes -TI, -NA, -RE and related words were inspected. Some exact stem pairs were found. A post-hoc NA/NI/NU environment test suggested enrichment after *56, but independence, damage and multiple-hypothesis testing invalidate any claim of established grammar. Early proposals of plural -NA were downgraded.

## Stage 09 — Introducing a machine-readable corpus
A user-supplied 1,884-record JSON dataset enabled local computational queries. Inspection revealed 695 nonempty word lists, 762 structured sign lists and 1,709 Unicode streams. The different fields were traced to different upstream sources and not treated as independent attestation. Duplicates and variant sigla were flagged.

## Stage 10 — *56 and lexical neighborhoods
Word forms around *56 were extracted. Potential matches to PA3-derived readings were explored, then treated as likely source/graph normalization questions rather than a phonetic breakthrough. The principle of complete source-level sign disambiguation was adopted.

## Stage 11 — Containers and botanical vocabulary
HT 31 vessel-list candidates (QA-*56, SU-PU, KA-RO-*56, SU-*56-RA, PA-TA-QE) were explored alongside speculative external lexemes. Separate investigations covered KU-MI-NA/cumin and JA-NE/wine, while stressing that commodity logograms and spoken names must be independently linked.

## Stage 12 — Textiles and wool
A559, MA-RU, A558–A562, HT 38 and textile signs were reviewed. The potential MA+RU wool association was classified as a scholarly working hypothesis. The standalone MA-RU in a unit-entry list was a key reason not to elevate the comparison to a translation.

## Stage 13 — A500–A699 compound signs
Exploratory audits described the distribution and frequency of compound signs and identified the importance of source-specific categories and graphic variants. A646 in HT 33 was examined as a possible aromatic plant-related sign; a species identification was not established.

## Stage 14 — Olive oil series
A610, A618 and A622 were compared as likely components of an OLE sign family, alongside A608/A619/A620. Selected ratios in HT 28a and HT 101 generated an apparent U:KI 4:1 relation, but HT 91 and unverified administrative units prevented generalization. A possible KI/ KI-RO semantic link became a testable hypothesis.

## Stage 15 — Direct falsification attempt and publication
A new computation on the exact local JSON snapshot (SHA-256 recorded in the corpus report) found **zero joint A618/KI-RO records** among 496 dual-layer records; the expected overlap under naive independence was only 0.339. Structured cooccurrence counts for A610/A618/A622 were corrected, and GitHub documentation, code, offline tests and CI were created.

## Central outcome
We have **not deciphered Linear A**. We have built an auditable set of questions, arithmetic checks, corpus quality warnings, archaeological analogies, negative results and scripts suitable for future critical research. The chief advancement is methodological transparency and the ability to retract unsound claims rather than presenting coincidences as breakthroughs.
