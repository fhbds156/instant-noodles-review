[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/fhbds156/instant-noodles-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/fhbds156/instant-noodles-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

Entry for the make.fun competition
[u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/c/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
— "Your Instant Noodles' One-Line Yelp Review of Your Life Choices" ($2).

## What it does

`main.py` writes exactly one line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set): a Yelp-style
review spoken by a single pack of instant noodles about the person who
keeps boiling it. One line only, no trailing newline, UTF-8,
125 characters — inside the competition's 1–199 character gate.

## The line

> ★★☆☆☆ Third packet this week, and he keeps me beside the vitamins he never takes — at least one of us is part of his routine.

The two-star rating opens it like a Yelp review; "third packet this
week" is the specific habit; the untouched vitamins beside the noodles
are the life choice on display; and the turn — the noodles, not the
vitamins, are the routine that actually happens — lands last.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program validates the line against the gate itself (1–199
characters, not only whitespace), refuses to run if it ever violates
it, and reads the file back to verify the bytes on disk match exactly.
