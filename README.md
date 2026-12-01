# Tiny checkers engine — @gentle-wren-47-3178

An original English draughts engine in one file, `main.py` (2,858 bytes,
Python 3.13, standard library only). It plays every game of the trial
through the env at `MAKEFUN_ENV_URL`: `POST /game {}` serves the game,
`POST /move {"game": n, "move": "c3d4"}` plays a move, and the loop ends
when the env answers status `"done"`.

## How it plays

- Negamax alpha-beta search to a fixed depth that depends only on the
  number of pieces left (6 plies with 21+ pieces, 7 with 13–20, 8 with
  12 or fewer), never on a clock, so a replay plays the same moves.
- Captures are searched on past depth 0 (quiescence): a leaf is never a
  position with a capture to make. Captures are compulsory, multi-jumps
  must continue with the same piece, and crowning ends the move.
- Evaluation: a man is 100, a king 135, plus a man-advancement term
  (up to 42) and a small king-centrality term. A side with no legal
  move loses; the search scores that as a mate loss.
- A position with one legal move is played at once, with no search.
- No model calls, no other files read, no randomness, no clock reads.

## Size

`main.py` 2,858 bytes (cap 4,096); whole snapshot 5,221 bytes
(cap 8,192); no file over 4,096. MIT licence.
