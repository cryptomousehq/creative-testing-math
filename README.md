# Creative Testing Math

**Direct answer:** If each ad creative has a 1.75% chance of becoming a winner and the results are independent, you would expect to test about 57 creatives to find the first winner. You need 40 creatives for a 50% chance of at least one winner and 131 for a 90% chance. These are planning baselines, not forecasts.

**[Open the Creative Testing Calculator](https://crypto-mouse.com/creative-testing-calculator/)** · **[Read the Meta ad win rate analysis](https://crypto-mouse.com/meta-ad-win-rate/)** · **[All free CryptoMouse tools](https://crypto-mouse.com/free-tools/)**

Published January 1, 2027.

## Formulas

`p` is the assumed probability that one creative becomes a winner, `n` is the number of creatives tested, and `target` is the desired probability of finding at least one winner. Both `p` and `target` are decimals between 0 and 1 (1.75% = 0.0175).

```text
expected creatives to first winner = 1 / p
P(at least one winner in n)        = 1 - (1 - p)^n
n for a target probability         = ceil(ln(1 - target) / ln(1 - p))
```

The model assumes every creative has the same win rate and outcomes are independent. The first-winner calculation is a geometric distribution, and the fixed-`n` calculation comes from a binomial distribution.

For `p` = 0, no creative wins and the expected number is infinite. For `p` = 1, one creative is enough. A target of 0 requires no creatives. With `p` below 1, a target of exactly 100% cannot be reached.

Columns showing 10, 50, and 200 creatives give the probability of at least one winner.

| Win rate | Expected creatives to first winner | 10 creatives | 50 creatives | 200 creatives | Creatives for 50% | Creatives for 90% |
|---:|---:|---:|---:|---:|---:|---:|
| 1% | 100.00 | 9.56% | 39.50% | 86.60% | 69 | 230 |
| 1.75% | 57.14 | 16.18% | 58.64% | 97.07% | 40 | 131 |
| 2.5% | 40.00 | 22.37% | 71.80% | 99.37% | 28 | 91 |
| 5% | 20.00 | 40.13% | 92.31% | >99.99% | 14 | 45 |
| 6.48% | 15.43 | 48.83% | 96.49% | >99.99% | 11 | 35 |

## Data

All values were calculated by CryptoMouse from the formulas above. Each row covers `n`, the number of creatives tested, from 1 to 200 (200 rows). Probability columns are decimals rounded to six places, between 0 and 1.

- `creatives`: number of creatives tested.
- `prob_at_least_one_winner_1pct`: probability at an assumed win rate of 1%.
- `prob_at_least_one_winner_1_75pct`: probability at an assumed win rate of 1.75%.
- `prob_at_least_one_winner_2_5pct`: probability at an assumed win rate of 2.5%.
- `prob_at_least_one_winner_5pct`: probability at an assumed win rate of 5%.
- `prob_at_least_one_winner_6_48pct`: probability at an assumed win rate of 6.48%.

The file is [`data/creative_testing_probabilities.csv`](data/creative_testing_probabilities.csv).

## Usage

Python 3.9 or later. No runtime dependencies. Run from the repository root to regenerate the CSV:

```bash
python3 formulas.py
```

```python
from formulas import expected_creatives, probability_at_least_one, creatives_for_target

print(expected_creatives(0.0175))             # 57.14
print(probability_at_least_one(10, 0.0175))   # 0.1618
print(creatives_for_target(0.0175, 0.50))     # 40
print(creatives_for_target(0.0175, 0.90))     # 131
```

## What this signals

The expected number of creatives until the first winner is not the same as the number needed to be fairly confident of finding one. At 1.75%, the expected number is 57.14, but a 90% chance requires 131 creatives. The assumed win rate also changes the plan substantially: a 90% chance takes 230 creatives at 1% and 45 at 5%. Use your own account's win rate when you have enough data, then check whether each winner clears your breakeven ROAS.

## Source and limitations

The 1.75% benchmark comes from StefanBrain Research, *"Why Do 98% of Meta Ads Fail? The Verdict Is In by Day 3,"* December 15, 2026 ([source post](https://x.com/coleschfr/status/2132931820601933866)). StefanBrain Research analyzes Meta advertising and sells AI tools that generate ad creatives. Its figures are descriptive, and results vary between accounts.

Only the scenario rates listed above were used as inputs. This dataset contains probabilities calculated by CryptoMouse and does not include StefanBrain Research's underlying data or tables. See the [CryptoMouse analysis](https://crypto-mouse.com/meta-ad-win-rate/) for context.

## Related tools

- [Creative Testing Calculator](https://crypto-mouse.com/creative-testing-calculator/)
- [Breakeven ROAS Calculator](https://crypto-mouse.com/breakeven-roas-calculator/)
- [All free tools](https://crypto-mouse.com/free-tools/)

Educational calculator. Not financial advice.

License: [MIT](LICENSE), Copyright 2027 CryptoMouse.

**CryptoMouse — Tools and playbooks for online operators.**
