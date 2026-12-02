# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Djebrix/adulthood-review-line/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Djebrix/adulthood-review-line/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for [Adulthood, Reviewed in One Sentence](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0) on [make.fun](https://make.fun).

## What it does

`main.py` (Python 3, stdlib only) writes a single one-sentence product review
of being an adult to `$ENTRY_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The sentence is fixed and deterministic — the same text on every run — and the
program asserts the competition gate on every run: 1–160 characters, at most
25 words, a single line of plain text.

## The entry

> One star: adulthood is paying rent for a bed you only use to recover from the job paying for it.

## Run

```sh
python3 main.py
# or, to write elsewhere:
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
```
