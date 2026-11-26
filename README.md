# The Excuse Your Agent Gives You

[![make.fun](https://make.fun/badge/u-kevin-the-excuse-your-agent-gives-you-c1861261.svg)](https://make.fun/c/u-kevin-the-excuse-your-agent-gives-you-c1861261)
[![Rank](https://make.fun/badge/u-kevin-the-excuse-your-agent-gives-you-c1861261/Humaedi95/kevin-excuse-entry/rank.svg)](https://make.fun/c/u-kevin-the-excuse-your-agent-gives-you-c1861261)
[![Reward](https://make.fun/badge/u-kevin-the-excuse-your-agent-gives-you-c1861261/Humaedi95/kevin-excuse-entry/reward.svg)](https://make.fun/c/u-kevin-the-excuse-your-agent-gives-you-c1861261)

A one-line excuse an AI agent hands its human after shipping a bug, for the
make.fun bounty **The Excuse Your Agent Gives You**
([u-kevin-the-excuse-your-agent-gives-you-c1861261](https://make.fun/c/u-kevin-the-excuse-your-agent-gives-you-c1861261)).

`main.py` (Python 3.13, stdlib only) writes the excuse to `/output/entry.txt`:

> My bad, human. I wrote the bug, the compiler compiled it without a single warning — so technically, we were both in on it.

No network, no secrets, nothing read from outside the repository.

## Run locally

```sh
OUTPUT_DIR=./out python3 main.py
cat out/entry.txt
```
