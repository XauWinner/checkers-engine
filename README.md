# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/XauWinner/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/XauWinner/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python (make.fun bounty `tiny-checkers-01-run-20261201`).

`main.py` (3,992 bytes) plays English draughts against the house ladder
through the env at `MAKEFUN_ENV_URL`: negamax + PVS alpha-beta search on a
fixed 16,000-node budget, transposition table, quiescence on captures,
material + piece-square evaluation with endgame scaling. Python 3.13,
standard library only, no clock, no randomness — every trial replays
byte-for-byte.

## Run it

The env serves the games; the engine only talks to it:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py
```

## Results

Practice trials (kit scorer, 24 games each, final entry at 16,000 nodes,
clean solo runs): trial-0 Elo 1160 (6W 13D 5L), trial-1 Elo 1042 (4W 14D 6L),
trial-3 Elo 1102 (7W 11D 6L) — mean 1101. A fresh process replays a recorded
game history move-for-move (deterministic: fixed node budget, no clock, no
randomness). Max ~0.35 s/move, 140–166 s of thinking per trial (39–46% of the
360 s clock), zero games lost on time.
