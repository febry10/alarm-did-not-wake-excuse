# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

make.fun entry for [The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b).

## The entry

> I rang, you snoozed me, I rang again, you unplugged me — at some point this stopped being my job and became a hostage situation.

One line, 128 characters, in the alarm clock's own guilty voice: an escalating three-beat confession (rang / snoozed / unplugged) whose punchline reframes the job itself as a hostage situation.

## How it works

`main.py` writes the line to `/output/entry.txt` (or `$ENTRY_OUTPUT` when set, for local testing). It validates the gate first: non-empty, a single line, at most 160 characters.

```sh
python3 main.py
```
