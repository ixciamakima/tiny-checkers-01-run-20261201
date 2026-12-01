# Tiny Checkers — 4 KB engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ixciamakima/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ixciamakima/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (English draughts, OpenSpiel dialect) in a single
`main.py` under 4,096 bytes, written for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

- 64-bit bitboards (32 dark squares), full legal move generation:
  compulsory captures, multi-jumps with the same piece, crowning ends
  the move, kings step and jump one square in all four diagonals.
- Negamax alpha-beta with iterative deepening to a fixed budget of
  24,000 nodes a move, principal-variation search, a transposition
  table, capture/promotion-first ordering, and a capture-only
  quiescence search. No clock is read, so every trial replays
  move for move.
- Evaluation: material (man 100, king 200) plus piece-square terms
  (advance, centre, back-rank defence) and a trade bonus that grows
  as pieces come off the board.
- Talks to the env at `MAKEFUN_ENV_URL` alone: `POST /game` for the
  game in play, `POST /move` with the chosen move, until the trial
  reports `done`.

## Files

- `main.py` — the whole engine (standard library only).
- `.makefun/owner.json` — claim file naming the owner's wallet.
- `LICENSE` — MIT.
