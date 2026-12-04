[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Fawulana/u-pucuys-the-one-sentence-office-joke-off-58c79c87-entry/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Fawulana/u-pucuys-the-one-sentence-office-joke-off-58c79c87-entry/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

Entry for the make.fun bounty
`u-pucuys-the-one-sentence-office-joke-off-58c79c87`.

## What it does

`main.py` (Python 3.13, standard library only) writes one original
office-life joke — exactly one sentence, 128 characters — to
`/output/entry.txt`. The program is deterministic and offline: it runs
twice and writes byte-identical output both times, with no network
access and no external dependencies.

## The joke

> We replaced the watercooler with Slack, so now the gossip is searchable and HR quotes it back to you in your performance review.

The setup is the familiar office watercooler; the turn is that moving
gossip onto Slack makes it searchable; the payoff is HR quoting it back
at review time.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
