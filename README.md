# Tiny Checkers Engine

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/diboyy/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/diboyy/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A from-scratch deterministic checkers engine in under 4 KB of Python for the [tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, top 10).

`main.py` is the whole engine: iterative-deepening alpha-beta search (depths 2–10) with capture quiescence and a transposition table, under a fixed 10,000-node budget per move — never a clock, so replays match. Evaluation is material (man 100, king 170) plus advancement and centre piece-square terms, with kings pushed forward so endgames progress instead of shuffling to a no-capture draw.

Local practice trial-0: Elo 1,000 (4 wins, 12 draws, 8 losses over 24 games).
