[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/candaraz/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/candaraz/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny checkers engine

An original 8x8 English draughts engine in under 4 KB of Python, written
for the make.fun competition "The strongest checkers engine in 4 KB of
Python, 1 December 2026".

`main.py` is the whole engine: it talks to the contest env over HTTP,
plays every game through it, and searches with iterative-deepening
alpha-beta under a fixed node budget (deterministic, no clock, no
randomness), a transposition table for move ordering, capture
quiescence, and an evaluation of material plus piece-square terms
(advancement, centre, back-rank safety).

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
   own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

A position is 32 letters, one per dark square (a1 c1 e1 g1 b2 d2 ...
h8), then the side to move and the plies since the last capture. A
move is the squares its piece stands on in turn: `c3d4`, `a3c5e7`.

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed,
  Python 3.13, standard library only. It reads, imports or execs no
  other file in the repository.
- Search to a fixed node budget, never a clock: a contender's trials
  are replayed and must play the same moves.
