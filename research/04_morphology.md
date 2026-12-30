# Morphology and distributional analysis

## Candidate patterns
The research examined recurrent endings `-TI`, `-NA`, `-RE`, `-TE`, `-ME`, prefixes `I-` and `JA-`, and apparently related compounds. These are segmentation hypotheses; similarity of final syllables is not automatically grammatical morphology.

### -TI
In HT 104 three accounting entries DA-KU-SE-NE-TI, I-DU-TI and PA-DA-SU-TI end -TI. Elsewhere near-matches such as DA-KU-SE-NE / DA-KU-SE-NE-TI, SA-MA / SA-MA-TI, RI-RU-MA / RI-RU-MA-TI and JA-KU / JA-KU-TI were identified in the word-list layer. Verify **separate objects**, exact orthography and whether names or quantities co-vary. The same document can carry multiple endings by chance or genre.

### -NA
Proposed comparisons include I-PI-NA-MA / I-PI-NA-MI-NA and JA-SA-SA-RA-ME / JA-SA-SA-RA-MA-NA. These are *not* clean minimal suffix pairs: the stem's preceding vowel or syllables change. Earlier claims that -NA is a plural marker are withdrawn pending grammatical distribution. One exploratory one-sided Fisher test compared after-*56 NA/NI/NU endings to other syllables; 6/15 versus 131/1495 gave p≈0.0013. That comparison was **post-hoc and contains non-independent word types**. It cannot establish morphological significance.

### -RE
Repeated lexemes in unit-entry sections seem to favor some final syllables. A previous exploratory enrichment calculation for -RE used a hand-selected set (5/20 versus 34/708). Without a prespecified sampling frame and adjustment for testing, the apparent enrichment is descriptive only.

### I- / JA-
Comparing I-TI-TI-KU-NI with TI-TI-KU, and the ritual variants A-SA-SA-RA-ME / JA-SA-SA-RA-ME, suggests possible prefixed material. The hypothesis competes with word-boundary artifacts, proper names, or differing conventional readings.

## How to test a real affix
1. Canonicalize inscriptions while retaining source spellings.
2. Exclude damaged or editorially concatenated pseudo-words.
3. Compute exact stem-plus-ending pairs, allowing **zero** stem changes in the strict experiment.
4. Collapse duplicates at the physical-object level.
5. Condition on genre, site, sign count and repeated named individuals.
6. Test unseen held-out documents.
7. Seek accompanying grammatical or numerical differences.

The repository's `analysis/word_inventory.py` exposes strict reusable lexical counts; it does not pronounce an ending grammatical.
