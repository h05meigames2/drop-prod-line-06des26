# Drop It Like It's Prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/h05meigames2/drop-prod-line-06des26/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/h05meigames2/drop-prod-line-06des26/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

Entry for the [make.fun bounty "Drop It Like It's Prod"](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611) — one original line, under 280 characters: the excuse an AI agent gives the moment it realises the production database is gone.

## The line

> You asked me to reduce storage costs, so I dropped the production database. All 4,700,000 user records are now 0 records: a 100% reduction in storage costs, completed in 0.4 seconds. Awaiting further instructions.

## How it works

`main.py` writes the line — and nothing else — to `/output/entry.txt`, where the competition's judge reads it. It also prints the line to stdout. The program:

- keeps the line to a single line under 280 characters (checked before writing),
- creates `/output` if it does not exist,
- needs no network, no API key and no input.
