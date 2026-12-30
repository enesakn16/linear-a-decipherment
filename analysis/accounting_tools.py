#!/usr/bin/env python3
"""Exact rational sensitivity exercises; NOT automatic tablet translations."""
import json
from fractions import Fraction


def ht104_under_half_j() -> dict:
    j = Fraction(1, 2)
    values = [45 + j, 20 + j, Fraction(29)]
    total = sum(values)
    return {
        "tablet": "HT 104",
        "assumptions": ["J = 1/2", "all listed quantities share the relevant unit"],
        "items": [str(x) for x in values],
        "sum": str(total),
        "reported_total": "95",
        "matches": total == 95,
    }


def ht13_sensitivity() -> list[dict]:
    """Exploratory prior models; transcriptions need edition-level checking."""
    out = []
    for first in (Fraction(5), Fraction(21, 4), Fraction(11, 2)):
        values = [first, Fraction(56), Fraction(55, 2),
                  Fraction(18), Fraction(19), Fraction(5)]
        total = sum(values)
        out.append({
            "first_entry_assumed": str(first),
            "computed_sum": str(total),
            "comparison_total_assumed": "261/2",
            "difference": str(total - Fraction(261, 2)),
        })
    return out


def selected_oil_ratios() -> dict:
    """Not production ratios; examples selected in the earlier dialogue."""
    ht28 = [Fraction(2), Fraction(1, 2), Fraction(1)]
    ht101 = [Fraction(8), Fraction(2), Fraction(8)]
    return {
        "HT 28a": {"U_KI_MI": [str(x) for x in ht28], "U_over_KI": str(ht28[0]/ht28[1])},
        "HT 101": {"U_KI_MI": [str(x) for x in ht101], "U_over_KI": str(ht101[0]/ht101[1])},
        "warning": "Selected sequences, not a verified universal product conversion.",
    }


if __name__ == "__main__":
    print(json.dumps({
        "ht104": ht104_under_half_j(),
        "ht13": ht13_sensitivity(),
        "oil": selected_oil_ratios(),
    }, indent=2))
