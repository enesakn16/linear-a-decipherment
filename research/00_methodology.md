# Methodology and evidential standards

## The central question
Can administrative conventions, sign context, mathematical constraints, palaeography and cross-script comparison constrain the interpretation of the undeciphered Linear A language? We treat a constrained, falsifiable hypothesis as progress; proposing a plausible translation without a test is not progress.

## Evidence ladder
1. **Observable primary datum**: a sign or sequence at a specified inscription position, photographed or collated in an authoritative edition. Record the edition and any damage.
2. **Source transcription**: a reading in GORILA, SigLA, Younger, lineara.xyz or the merged corpus. This is *editorial evidence*, not unmediated ground truth.
3. **Reproducible corpus statistic**: a count over a named release and specific layer, with query, denominator, source conflicts, and code.
4. **Functional inference**: e.g., a word regularly follows entries whose numbers it sums; depends on correct numerical readings and syntactic segmentation.
5. **Semantic or grammatical hypothesis**: proposes a meaning of a suffix, administrative marker or phonetic group.
6. **Etymological identification**: requires regular sound correspondences, historically plausible chronology, morphology, multiple independent matches and contextual confirmation.

A high-quality argument states which rung it occupies, distinguishes transcription uncertainty from interpretation uncertainty, and points to counterexamples.

## Seven risks controlled by this project
- **Pseudoreplication**: joined tablets, faces, repeated sealings and alternative sigla count as multiple *records*, not necessarily independent physical texts.
- **Selection bias**: a shortlist of words chosen because they end in -NA cannot establish -NA as productive. Compare a control set of other endings and exposure opportunities.
- **Post-hoc statistics**: a p-value for an ending selected after browsing dozens of endings is exploratory, not confirmatory. Use a held-out sample or adjust for testing.
- **Sign identity and glyph layers**: a Unicode sign, a SigLA sign type and an editor's normalized transcription need not be equivalent. Track all independently.
- **Numeral parsing**: Linear A fractional signs are not decimal digits. Damaged numerals, line breaks, and merged records cannot be silently collapsed into totals.
- **Cross-script overreach**: some Linear A and Linear B signs share conventionally assigned values; that alone cannot demonstrate that the underlying languages match.
- **Semantic leakage**: a sign tagged OLE, VIN or TELA may be an accepted commodity *classification*; it is not proof of the Minos-language noun.

## Hypothesis template
Each hypothesis in `findings/hypotheses.md` records (a) attestation, (b) mechanism, (c) prediction, (d) opposing evidence, (e) verification status, and (f) next test. Terms "supported", "working", and "rejected" refer to a narrowly stated proposition, not to a grand decipherment.

## Reproduction protocol
Record source repository, release date or commit hash, SHA-256 of the local corpus, the exact `words` / `signs` / `unicode_text` layer, the query algorithm, filters, denominator, record-versus-object distinction, and unresolved readings. Preserve null and damaged values. Do not turn absence in the SigLA subset into evidence of absence in all Linear A.

## Linguistic controls
Personal names, toponyms, commodities, grammatical suffixes, and transaction indicators are distinct competing interpretations for repeated forms. Compare the same form across inscriptions and administrative genres, not just across languages that happen to sound similar.

## Scope
No claim is made to decipher syntax, phonology, religion, ethnic affiliation, or the identity of the language family. This archive records an evolving research conversation with corrections, not peer-reviewed findings.
