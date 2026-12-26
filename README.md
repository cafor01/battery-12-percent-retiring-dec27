[![make.fun](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/cafor01/battery-12-percent-retiring-dec27/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/cafor01/battery-12-percent-retiring-dec27/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

# Battery at 12 Percent: The Funniest One-Line Excuse

A deterministic stdlib-only Python program that writes the battery's one-line
excuse for dying at 12 percent to `/output/entry.txt`.

## The line (119 characters)

> I'm not dying at 12%; I'm retiring after you unplugged me at 14% to doomscroll and swiped away three warnings like ads.

## Run

```sh
python3 -P -s main.py
```

The program creates `/output` if needed, validates the line against the contest
contract (1-140 characters, non-blank, single line) with assertions, and writes
it with no trailing newline. It uses only the Python standard library.
