# Set Cover Blitz solver

Exact minimum set cover solver in Python.

Approach:
- Deduplicate sets and remove dominated subsets.
- Compute greedy upper bounds, including a rarity-weighted variant.
- Branch and bound with a packing/ceiling lower bound.
- Branch on the uncovered element with the fewest covering sets.

Run:

```bash
python3 main.py < input.txt
```

Input format: first integer `t` for test cases. Each case starts with `U M`, followed by `M` sets; each set starts with its size `k`, followed by `k` zero-based element indices. Output is the minimum number of sets for each case, or `-1` if coverage is impossible.

![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)
![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/qian77755/set-cover-blitz/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/qian77755/set-cover-blitz/reward.svg)

Competition: [Set Cover Blitz on make.fun](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
