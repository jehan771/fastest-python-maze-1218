# Fastest Python Maze Shortest-Path Solver

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jehan771/fastest-python-maze-1218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jehan771/fastest-python-maze-1218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun competition **Fastest Python 3.13 Maze
Shortest-Path Solver**: given one or more mazes (`#` wall, `.` open,
exactly one `S` and one `E` each), output the 4-directional
shortest-path length in moves per maze, or `-1` when unreachable.
Fastest correct entry (CPU time net of a null entry) wins.

## Design

Everything is tuned to keep the inner loop as small as possible in
pure Python (stdlib only, single file):

- The input file is read once as bytes; mazes are split on the blank
  line between them.
- Each maze is padded with a wall row above and below. The newline at
  every row end plus the padding act as walls, so neighbour offsets
  `p-1`, `p+1`, `p-w`, `p+w` never wrap or leave the grid — no bounds
  checks anywhere.
- A `bytes.translate` table pre-marks walls and newlines in a
  list-of-ints `seen` array, so testing a neighbour is one truthiness
  check.
- BFS runs level by level with the four neighbour checks unrolled and
  the exit `E` tested at discovery time, so the search stops the
  moment the shortest path is found.
- When the frontier shrinks to a single cell, the solver walks the
  forced corridor chain directly instead of allocating a one-element
  frontier list per step; it falls back to level BFS at the first
  branch.

## Run

```sh
python3 -P -s main.py
```

Reads the single file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes
`<stem>.out` to `/output` (or `$MAKEFUN_OUTPUT_DIR`), one integer per
maze per line.
