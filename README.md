[![make.fun](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)
[![Rank](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f/piratedyan-02/makefun-64-maze-speedrun/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)
[![Reward](https://make.fun/badge/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f/piratedyan-02/makefun-64-maze-speedrun/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f)

# The 64-Maze Speedrun: Least CPU Wins

Entry for the make.fun bounty **"The 64-Maze Speedrun: Least CPU Wins"** ($10, https://make.fun/bounty/u-bryanphan-the-64-maze-speedrun-least-cpu-wins-6dc2b54f), by @piratedyan-02.

Bit-parallel BFS in pure Python: each maze is one big-int bitmask (padded by a wall column each side so shifts never wrap), and each BFS layer expands the whole frontier in four directions with C-speed shifts. Exact minimum 4-directional steps from `S` to `E`, or `-1` if unreachable. Reads a batch from stdin (public sample format) or `/input/<id>.in` files to `/output/<id>.out`. Deterministic, standard library only, no network.

## Run

```sh
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```
