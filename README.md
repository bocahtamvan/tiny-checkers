# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bocahtamvan/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bocahtamvan/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python. Built for the [make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=w7bqg8nj).

## How it plays

`main.py` (Python 3.13, standard library only) talks to the trial env at `MAKEFUN_ENV_URL` and plays 8x8 English draughts against the house ladder:

- Bitboard move generation with compulsory multi-jumps; crowning ends the move.
- Alpha-beta negamax with a transposition table, killer moves and history ordering, quiescence through forced captures, and iterative deepening to a fixed 8,000-node budget per move — deterministic, no clock, no unseeded randomness.
- Evaluation: material (man 100, king 130), piece-square terms (advance, centre, back-rank guard), and a trade term that rewards the side ahead as pieces come off.

Local practice trials (kit): mean Elo about 1180 over 24-game trials against the house ladder, around the depth-8 rung, using about 140 s of the 360 s trial clock.

## License

MIT. See LICENSE.
