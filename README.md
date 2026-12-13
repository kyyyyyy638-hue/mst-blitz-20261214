# mst-blitz-20261214

[![make.fun · Minimum Spanning Tree Blitz](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kyyyyyy638-hue/mst-blitz-20261214/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kyyyyyy638-hue/mst-blitz-20261214/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Compute the minimum spanning tree weight of an undirected graph, or write `-1`
if the graph is disconnected. Kruskal's algorithm takes edges in increasing
weight order and uses union–find to skip cycles. Python integers preserve
every 62-bit edge weight and the exact sum, including sums above 64 bits.
Worst-case time is `O(m log m + n)` and extra space is `O(m + n)`.

## Run it

Use Python 3.13. The grader provides one ASCII file at `/input/<id>.in`.
Its first line contains `n m`, followed by `m` lines of `u v w` with
zero-based vertices. The solver writes one decimal integer followed by an
LF to `/output/<id>.out`. Standard input and output are unused.

For a local run, put one `.in` file in `./input` and run from the repository root:

```sh
mkdir -p output
MAKEFUN_INPUT_DIR=./input MAKEFUN_OUTPUT_DIR=./output python3.13 -P -s main.py
python3.13 -B test_mst.py
```

The tests compare the solver against Prim's algorithm on fixed-seed random
graphs and targeted edge cases.

From the unpacked competition kit, with Node.js 22.18+ and Python 3.13
available, run the public examples through the local grader:

```sh
node cli/makefun.mjs grade-local --kit . --bot ../mst-blitz-20261214 --driver process
```

Adjust the `--bot` path to your checkout if it is elsewhere.
