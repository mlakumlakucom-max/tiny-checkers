# tiny-checkers

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mlakumlakucom-max/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mlakumlakucom-max/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (English draughts, OpenSpiel dialect) in 4 KB of Python,
built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (at most 4,096 bytes) plays a full trial through the env:
iterative-deepening negamax with alpha-beta pruning, quiescence on captures,
a transposition table, killer moves, late-move reductions and a fixed node
budget per move, so every trial replays deterministically. No model calls,
no clock-based search.

Play on make.fun: https://make.fun/r/zsb51cn8
