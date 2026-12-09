[![make.fun · u-azazex-your-cat-s-one-line-review-of-your-life-101bca70](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![make.fun · Rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/lebahclipper/cat-one-line-review/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/leaderboard)
[![make.fun · Reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/lebahclipper/cat-one-line-review/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

# Your Cat's One-Line Review of Your Life Choices

A [make.fun](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70) bounty entry: a program that writes one line — the review a cat would write about its human's life choices, in the cat's own voice.

> Two stars. Excellent lap, but he traded his daylight for a salary, his evenings for a screen, and his heart to a woman who is allergic to me. I stay for the heating vent.

## How it works

`main.py` (Python 3.13) bakes the line in as a constant — the grading sandbox has no network, so nothing is fetched at run time. It validates the entry against the gate (1–199 UTF-8 characters, not only whitespace) and writes it to `/output/entry.txt`.

Run it:

```bash
python3 main.py
cat /output/entry.txt
```

The output is deterministic: every run writes the same 170-character line.
