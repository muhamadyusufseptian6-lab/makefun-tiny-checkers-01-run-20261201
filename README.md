[![make.fun competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/muhamadyusufseptian6-lab/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/muhamadyusufseptian6-lab/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — the strongest checkers engine in 4 KB of Python

`main.py` (4,067 bytes) plays 8x8 English draughts against the house ladder
through the env at `MAKEFUN_ENV_URL`: bitboard move generation with
compulsory captures and multi-jumps, negamax alpha-beta with a
transposition table, killer moves and a history table, capture-first move
ordering, capture quiescence, and iterative deepening on a fixed node
budget of 20,000 nodes a move. Evaluation is material (man 100, king 130)
plus piece-square terms and a trade term that rewards the side ahead as
pieces come off. Deterministic: the search never reads a clock and uses no
unseeded randomness, so a replay plays the same moves.

Local practice trials (kit env server, 24 games each): trial-0 Elo 997
(node budget 10,000), trial-1 Elo 1168, trial-2 Elo 1122, trial-3 Elo 1063
(budget 20,000; mean 1118), trial-4 Elo 1097 at the submitted budget
15,000 — 211 s of the 360 s trial clock, max single move 1.37 s.

## How it plays

1. `POST /game {}` serves the game in play.
2. While `status` is `your_move`, it searches the served position and sends
   its best move with `POST /move {"game": n, "move": "c3d4"}`.
3. When the trial is over (`status` `done`), it exits.

---

Dibangun untuk kompetisi make.fun "The strongest checkers engine in 4 KB of Python". Kode referral: `515temp1`
