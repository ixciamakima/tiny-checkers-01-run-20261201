# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ixciamakima/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ixciamakima/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong English draughts (8x8 checkers) engine in a single `main.py` under
4,096 bytes, written for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201)
"The strongest checkers engine in 4 KB of Python".

## How it plays

`main.py` talks to the trial env over HTTP and plays up to 24 games against
the house ladder, from a random mover up to alpha-beta searches giving odds.

- 32-square bitboards, full legal move generation: compulsory captures,
  multi-jumps, crowning ends the move.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (deterministic: no clock, no unseeded randomness), transposition table,
  killer/history-style move ordering (captures and crowning first).
- Quiescence: the search continues through forced captures at the leaves.
- Evaluation: material (man 100, king 200) plus piece-square terms for
  advancement, centre and back-rank defence, and a trade bonus that grows
  as pieces come off — in the spirit of the house engines' published
  evaluation.

## Files

- `main.py` — the whole engine (Python 3.13, standard library only).
- `LICENSE` — MIT.
