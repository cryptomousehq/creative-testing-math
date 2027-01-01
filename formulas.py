#!/usr/bin/env python3
"""Generate the CryptoMouse creative testing probability table.

Python 3.9+, standard library only.
All win rates and target probabilities are decimals between 0 and 1.
"""
import csv
import math
from pathlib import Path

WIN_RATES = (
    ("1", 0.01),
    ("1_75", 0.0175),
    ("2_5", 0.025),
    ("5", 0.05),
    ("6_48", 0.0648),
)
OUTPUT = Path(__file__).resolve().parent / "data" / "creative_testing_probabilities.csv"


def _probability(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number between 0 and 1")
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f"{name} must be a number between 0 and 1")
    return float(value)


def expected_creatives(p):
    """Expected number of creatives until the first winner."""
    p = _probability(p, "p")
    if p == 0:
        return math.inf
    return 1 / p


def probability_at_least_one(n, p):
    """Probability of at least one winner in n independent creatives."""
    p = _probability(p, "p")
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if p == 1:
        return 1.0 if n > 0 else 0.0
    return -math.expm1(n * math.log1p(-p))


def creatives_for_target(p, target):
    """Smallest number of creatives whose probability reaches target."""
    p = _probability(p, "p")
    target = _probability(target, "target")
    if target == 0:
        return 0
    if p == 1:
        return 1
    if p == 0 or target == 1:
        raise ValueError("target is unreachable at this win rate")
    n = math.ceil(math.log1p(-target) / math.log1p(-p))
    # Correct floating-point error near an exact integer.
    if n > 0 and probability_at_least_one(n - 1, p) >= target:
        n -= 1
    elif probability_at_least_one(n, p) < target:
        n += 1
    return n


def column_name(label):
    return f"prob_at_least_one_winner_{label}pct"


def write_csv(path=OUTPUT):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["creatives"] + [column_name(label) for label, _ in WIN_RATES])
        for n in range(1, 201):
            writer.writerow([n] + [f"{probability_at_least_one(n, p):.6f}" for _, p in WIN_RATES])
    return path


if __name__ == "__main__":
    print(write_csv())
