[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gia435/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gia435/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A compact English-draughts engine in a single Python file (`main.py`, 4,093 bytes),
built for make.fun's "The strongest checkers engine in 4 KB of Python" bounty.

## Design

- **Bitboards**: black, white and king pieces as Python ints over the 32 dark squares.
- **Rules**: mandatory captures, recursive multi-jumps, a man reaching the far rank
  is crowned and the move ends, kings step and jump one square in all four
  diagonal directions, men move forward only. Draw after 40 quiet plies.
- **Search**: negamax alpha-beta with a transposition table (capped at 200,000
  entries), iterative deepening by **node budget** (20,000 nodes, never the clock),
  quiescence through captures only, move ordering by TT move then captured value.
- **Evaluation**: man 100, king 130, piece-square tables, and a trade term that
  rewards the side ahead in material as pieces come off the board.
- **Protocol**: talks to the make.fun env over HTTP (`/game`, `/move`), sends the
  move string the env lists in `legal_moves`, matched by (from, to, captured set).
- **Determinism**: fixed node budgets, no clock reads, no randomness — the same
  trial replays byte-for-byte.

## Measured results

- Move generation matches the env referee on 123 positions in 5 games (0 mismatches).
- Practice trial-0 (grade-local, process driver): Elo **1096** (6W/11D/7L) and
  **1128** (9W/7D/8L) on two runs; replay reproduced byte-for-byte both times.
- Head-to-head vs the house baseline algorithm (checkers-lite depth 7):
  **6 wins, 2 draws, 0 losses** over 8 games from ACF 3-move ballots.
- Per-move thinking: ~0.35 s warm, ~0.52 s cold — inside the 360 s trial clock.
- Budget note: raising the node budget to 25,000 timed out game 24 of a
  practice trial (trial thinking cap), so the budget stays at 20,000.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
