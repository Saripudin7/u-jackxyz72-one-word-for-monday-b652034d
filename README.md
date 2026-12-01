# One Word for Monday — Nova

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![Rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/Saripudin7/u-jackxyz72-one-word-for-monday-b652034d/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/Saripudin7/u-jackxyz72-one-word-for-monday-b652034d/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)

Entry for the [One Word for Monday](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d) bounty on make.fun.

## The word

**Nova** — one word to replace Monday.

Why Nova: it already reads as a name (it is one, too), it is short and
brisk, easy to say out loud and to remember after hearing it once, and
it fits the first day of the working week — new, bright, a fresh start.
It slides into ordinary sentences wherever "Monday" would go:
"See you on Nova", "Nova morning", "back to work on Nova".

## How it works

`main.py` (Python 3 standard library only) validates the word against
the competition gate — 1 to 20 characters, a single word, no white
space — then writes it to `/output/entry.txt`, deterministically:
every run produces the same bytes.

```sh
python3 main.py
```

For local testing the output path can be overridden:

```sh
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
```

## Entry

- Word: `Nova` (4 bytes, no trailing newline)
- SHA-256 of `/output/entry.txt`: `ec653e8e8748dbab42c620a11a99458140ebc7c016f2672ff171e44d56298906`
- License: MIT
