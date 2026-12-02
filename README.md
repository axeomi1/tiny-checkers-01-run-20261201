# Tiny Checkers — a 4KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/axeomi1/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/axeomi1/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch 4,012-byte checkers engine in Python (stdlib only): 32-square board, recursive multi-jump generation with compulsory capture, negamax alpha-beta with PVS, transposition table (incremental Zobrist), killer moves + history heuristic, iterative deepening to depth 10 (12–13 in ≤6-piece endgames), fixed 10,000-node budget per iteration (deterministic, never clock-based), quiescence through forced captures, and the 40-ply no-capture draw rule. Practice Elo ≈1192.
