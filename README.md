# maze-blitz-solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kerry2803/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kerry2803/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast shortest-path solver for batches of mazes, in pure Python 3 standard library. It reads a batch from `/input/<id>.in` and writes one shortest 4-direction S-to-E distance per maze to `/output/<id>.out` (-1 when E cannot be reached).

## How it works

Bidirectional breadth-first search, always expanding the smaller frontier first, over one flat grid padded with walls so no bounds check is ever needed. Walls and visited cells share one byte mask built with `bytes.translate`, and each side keeps an exact distance list so the first meeting found is the true shortest path. Neighbours are written out by hand and the own-side visited check comes first, because a cell can never be visited by both sides without the meeting already having been caught.

## Run it

```sh
python3 main.py
```

The grader mounts the case at `/input/<id>.in`; run locally, pass the paths explicitly:

```sh
python3 main.py <input-file> <output-file>
```

After writing the output, the program re-reads it and verifies it matches the computed answers and holds one answer per maze.

## Speed

Local benchmarks (Python 3.12, min of 3 runs per test, wall clock including interpreter start): worst test 73 ms, typical 28–51 ms — far under the 0.75 s per-test cap. Correct on the 3 official dev examples and on 20 custom hidden-like test batches (hundreds of mazes: random walls, rooms and doors, caves, serpentine corridors, braided perfect mazes, pocket-unreachable, open grids, edge cases up to 120x120). Two runs on the same input write byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
