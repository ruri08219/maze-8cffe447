# maze-8cffe447

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ruri08219/maze-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ruri08219/maze-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest Python 3.13 maze shortest-path solver: reads every maze in /input/<id>.in (mazes separated by one empty line) and writes one move count per maze to /output/<id>.out, -1 when E is unreachable. Each maze is parsed by byte scan into a wall-padded byte grid (integer cell indices, no per-cell allocation). Wall-free grids answer by Manhattan distance and one-row/one-column grids by a wall scan between S and E. Dense mazes (at least 48% walls: perfect and dense mazes) and mazes with a spanning wall line (serpentines, wall lines) run a level BFS over the padded grid. Open, random-wall, pillar and room mazes run an exact Dial-bucket A* with the Manhattan heuristic and depth-first tie-breaking inside each f bucket, guarded by a capped flood fill from E (settles enclosed-E mazes) and an expansion cap that falls back to BFS when the heuristic stops pruning. Validated against an independent naive BFS: all 3 kit examples pass, 4,607 generated mazes (random walls, perfect and looped mazes, serpentines, pillars, rooms, wall lines, single rows/columns, enclosed E, no-path cases) with 0 mismatches. In-process benchmark over 20 generated test files (perfect, looped, random, open, pillar, serpentine, wall-line, mixed): 353 ms total against 959 ms for a plain deque BFS reference, 2.72x faster; kit practice test 40.6 ms against 86.9 ms.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=e2sxs7f4&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
