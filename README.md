# Minimum Spanning Tree Blitz — fastest solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Helo13/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Helo13/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

`main.py` (Python 3.13, standard library only) reads the graph from the
single file in `/input` and writes the total weight of a minimum spanning
tree — or `-1` when the graph is not connected — to the matching file in
`/output`.

Approach: the fixed input format (single spaces, LF endings) becomes a JSON
array of integers by translating spaces/LFs to commas, so the C scanner in
`json` parses every integer in one pass. Then Kruskal: edge indices sorted
by weight with the built-in sort (faster than sorting `(w, u, v)` tuples,
especially with many repeated weights), and an iterative union-find with
path halving and union by size, stopping as soon as `n - 1` edges are taken.
Exact big-integer arithmetic throughout, so weights up to `2^62 - 1` and
totals past `2^63` are written in full. Loops, repeated edges, zero weights
and disconnected graphs are handled.
