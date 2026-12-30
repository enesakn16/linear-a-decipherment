# Numerals, fractional signs, and accounting consistency

## Why arithmetic is a promising tool
Some values can be inferred from balance equations even when speech cannot. A tablet with quantities `45 + J`, `20 + J`, `29`, and total `95` implies `2J = 1` **under the same measure and no omitted values**; therefore J = 1/2. HT 104 supplies such a worked constraint.

## Common candidate fractional values
**Illustrative conventional/working readings, not universal facts:**

| Sign label | Proposed value | Confidence or caveat |
| --- | --- | --- |
| J | 1/2 | Supported by simple balancing examples |
| E | 1/4 | Widespread working assignment; verify local corpus |
| B | 1/5 | Literature-dependent |
| D | 1/6 | Literature-dependent |
| F | 1/8 | Literature-dependent |
| K | 1/10 | Literature-dependent |
| L2 | 1/20 | Literature-dependent |
| H | disputed | Published hypotheses include 1/16, 3/10 and other values |
| A | disputed | Different denominator proposals |

Do not silently turn these labels into decimal numbers and aggregate across unrelated commodities.

## HT 13: mismatch sensitivity
An earlier analysis reconstructed six items as 5.5, 56, 27.5, 18, 19 and 5, totaling 131 versus a reported KU-RO 130.5. If the first damaged fractional placement instead gives 5, they total 130.5. This is a **sensitivity example**, not a claim that the first sign must be 0.

## HT 123/124: olive-related accounting
The joined record `HT 123+124a` contains KI-TA-I, PU-VIN, SA-RU, DA-TU, signs conventionally glossed OLIV and A308, multiple KI-RO entries, and KU-RO. A proposed ratio of about four olive units to one processed-product unit was explored. The original conversation entertained tax, processing yield and commodity-measure interpretations. The ratio is **not established** because lineation, reading of decimal-like fractions, and the definition of the associated unit require review. A "4:1 rule" should not be claimed as an ancient practice.

## HT 34 and fractional ordering
A previous toy model imposed an assumption that fraction signs occur in strict descending value order in each adjacent pair. Algebraic enumeration under hand-selected pairs left hypothetical H denominators such as 3, 7 and 9. Those values are **conditional on a likely overstrong ordering axiom**; the result is a mathematical exercise, not evidence of the sign's true value. Comparing H and K in HT 34 shows why the axiom must be source-checked.

## Stronger method
For each document, record exact glyph sequence, editorial readings, commodity, numerical sequence, flags for lacunae, exact fraction symbols, and any visible KU-RO or KI-RO. Derive linear constraints and solve over rational numbers. Partition by measure / commodity. Reject any result that relies on grouping separate accounting sections.

## Reproducible example
```python
from fractions import Fraction
items = [Fraction(45) + Fraction(1,2),
         Fraction(20) + Fraction(1,2),
         Fraction(29)]
assert sum(items) == 95
```
This computes a conditional arithmetic statement. It does **not** prove the inscription's administrative semantics.
