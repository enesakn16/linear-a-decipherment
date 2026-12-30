# Accounting terminology and administrative structure

## KU-RO
`KU-RO` is conventionally interpreted as a total on Linear A accounting records. The interpretation rests on its position and repeated arithmetical behavior, not on a demonstrated connection to an external language. A total is a functional gloss, not a phonological decipherment.

`PO-TO-KU-RO` is commonly interpreted as a higher-level or grand total. Investigate the PO-TO segment as possible derivation or compound formation, but a straightforward "PO-TO means grand" conclusion is not warranted.

## KI-RO
`KI-RO` occurs in administrative contexts which may mark a shortfall, remainder, debt or liability. Distinguish what is *outstanding* from what is *missing*; these are different economic propositions. `A-KI-RO`, `KI-RA`, and similar-looking forms cannot automatically be assigned the same root or inflection.

### HT 117a: controlled unit accounting
The `KI-RO` section carries ten lexemes, each with one unit in the inspected glyph stream, followed by `KU-RO 10`: U-SU, MI-TU, KU-RA-MU, MA-RU, KU-*56-NU, TU-JU-MA, U-DI-MI, MI-RU-TA-RA-RE, TE-*56-RE and NA-DA-RE. That is a clean integer correspondence.

What can be inferred: the document enumerates ten individual units in a section distinguished by `KI-RO`. What cannot: the entries must be missing people, taxes, livestock, or wool. All remain live alternatives.

### HT 104: arithmetic control
The common reconstruction 45.5 + 20.5 + 29 = 95 supports the standard value of the J fractional sign in an ordinary totaling context. The entries are DA-KU-SE-NE-TI, I-DU-TI and PA-DA-SU-TI; all three end -TI but they were sampled from a single document genre and do not establish the function of -TI.

### HT 34: contradictory numerical reports
Previous exploratory analysis of HT 34 assumed both a `100 = 70 + 30` KI-RO pattern and, elsewhere, a reading of 37 in the damaged final amount. The inspected glyph stream contains the integer 100, later 70, and an ending whose numerical reading cannot be determined safely by eyeballing codepoints. Treat any 100=70+30 assertion for **this exact copy** as an unverified prior interpretation until confronted with GORILA/SigLA's detailed transcription.

### HT 86a and HT 95b
The forms SA-RU, KU-NI-SU, DI-DE-RU and MI-NU-TE recur. Such recurrence supports investigation into a shared registry or person/place names. It does not establish that those names denote offices or that an allocation was uniform without reading the precise amounts.

## Hypothesis: are KI and KI-RO connected?
Some inventories have an oil-related compound sign transcribed `OLE+KI`. It is tempting to see KI as the abbreviation of KI-RO and interpret that compound as oil outstanding in an account. A rigorous test needs:
1. A predefined independent list of **KI-RO** documents, including source and layer.
2. An independent list of **OLE+KI** documents, incorporating all variant sign codes.
3. An exact contingency table with odds ratio and background rates, conditioning on document type, location and date.
4. Inspection of tablets where both co-occur: are the quantities arithmetically related?
5. A negative control using unrelated oil attachments.

In the previous conversation the KI = KI-RO reading was at times described too confidently. Here it is explicitly **untested** until the full procedure is run.

## Strategy
Prefer a stable accounting function over a premature lexical translation; calculate independently using exact integer and fraction glyphs before assigning words. See `research/03_fractions.md` and `analysis/sign_cooccurrence.py`.


## Newly computed KI-RO × A618 test (2026-12-30)
The hypothesis that an oil-related KI component abbreviates KI-RO was checked in the merged corpus. Eligible documents must have both nonempty structured `signs` and a nonempty `words` list; **496** meet this condition. Structured A618 occurs in **14** eligible records; `ki-ro` in **12**; cooccurrence is **zero**. Therefore the simple 'co-occurs wherever KI-RO is written' prediction has **no supporting record** in the available double-annotated sample. The result does not exclude an association: the null expected overlap under naive independence is only 0.339 documents, and many documents lack a `words` layer. The registered hypothesis survives only as a question for a broader, palaeographically audited dataset. Avoid presenting the abbreviation as deciphered.
