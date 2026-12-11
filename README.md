# 0/1 Knapsack Blitz — exact solver

[![bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Zhou-bit0724/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Zhou-bit0724/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

`main.py` (Python 3.13, standard library only) reads the batch from
`/input/<id>.in` and writes one answer per case to `/output/<id>.out`.
Standard input is closed and standard output is not read by the harness.

## Method, picked per case

With `n` = usable items (weight ≤ W, value > 0), `tw` = their total weight,
`tv` = their total value:

| Case | Method |
| --- | --- |
| `tw <= W` | They all fit: answer is `tv`. |
| `n*W <= 2,000,000` (and cheapest) | DP over capacities. |
| `n*tv <= 2,000,000` (and cheapest) | DP over values (min weight per value). |
| `n <= 30` | Meet in the middle: 2^(n/2) subsets per half, Pareto frontier + binary search. |
| otherwise | Pareto frontier of (weight, value) pairs (fallback; the rules guarantee one of the four bounds holds). |

Zero-value items never change the answer and are dropped up front. The DP
inner loops are slice/list-comprehension based so the per-cell work runs at
C speed; only the per-item outer loop is Python. Input is read as bytes and
split once; imports are `os` and `bisect` only.

## Run

The harness runs `python3 main.py` once per test with the test file as the
only file in `/input`. To reproduce locally:

```sh
mkdir -p /tmp/k-in /tmp/k-out   # use real /input and /output in the harness
cp <id>.in /input/
python3 main.py                 # writes /output/<id>.out
```
