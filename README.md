# Pitch a Game in One Line

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/GeMseN-Test/pitch-game-20261202.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/GeMseN-Test/pitch-game-20261202/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/GeMseN-Test/pitch-game-20261202/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [Pitch a Game in One Line](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) bounty on make.fun — one line, no more than 140 characters, pitching an original game idea to a publisher. A private judge model compares entries two at a time on originality, clarity, and how badly it wants to play; the top five pitches share a $2 reward.

## The pitch

> DEAD MAN'S LIST: I solve murders using only the victims' shopping lists, and the killer keeps adding items to mine.

115 characters. First person, one concrete detail (the victims' shopping lists), twist at the end (the killer is now writing on *my* list).

## How it works

`main.py` writes the pitch to `/output/entry.txt` — deterministic, no network, no randomness, so the grader's two runs agree. The sealed scorer gates it at 1–140 characters; the judge then plays it pairwise against the field.

Run it:

```sh
python3 main.py
```
