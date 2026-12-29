# Week 2 Results

## Candidate task comparison

All scorecards were run with `--n 50 --k 4`.

| Task | Level | Base accuracy | Mixed groups | Average completion length |
|---|---|---:|---:|---:|
| Force calculation | 1 | 20% | 56% | 137 tokens |
| Force calculation | 2 | 19% | 54% | 149 tokens |
| Calendar reasoning | 1 | 8% | 30% | 182 tokens |
| Calendar reasoning | 2 | 1.5% | 6% | 146 tokens |
| Number sequence | 1 | 27% | 66% | 148 tokens |
| Number sequence | 2 | 16% | 52% | 167 tokens |

## Selected task: Force calculation

I selected Force calculation because its performance was relatively consistent across both difficulty levels, with accuracy around 20% and very little truncation. On inspecting the completions, I found that the model often calculated the correct numerical answer but failed to put it inside the required `<answer>...</answer>` tags, resulting in zero reward. Some genuine calculation errors and malformed answer expressions were also observed. Number Sequence had higher Level 1 accuracy but showed more reasoning errors and truncation, especially at Level 2. Calendar reasoning performed poorly at both levels, so I eliminated it.
