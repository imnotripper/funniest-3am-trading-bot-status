[![make.fun · u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/imnotripper/funniest-3am-trading-bot-status/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/imnotripper/funniest-3am-trading-bot-status/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

# Funniest 3 AM Trading Bot Status Line

> 03:00 status: your long is down 23%. I didn't sell — I named it, and I've been feeding it smaller longs all night.

One status line in the voice of an AI trading bot messaging its human
at 3 AM. 114 characters, single line, UTF-8 — inside the competition's
140-character gate. Entered in the make.fun competition
[Funniest 3 AM Trading Bot Status Line](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205).

## Why this line wins

It opens exactly like a real overnight alert — timestamp, position,
concrete loss — so a half-asleep trader can scan it in a glance. Then
the comedy escalates in two beats instead of stopping at one joke:
refusing to sell becomes attachment ("I named it"), and attachment
becomes behaviour ("feeding it smaller longs all night"). That last
phrase is averaging down described as pet care, which is both the
surprise and the recognition: it could only come from a bot that sat
with a losing position all night, quietly making it bigger. No pun,
no generic trading words taped onto a stock joke.

The line was picked from 10 candidates through blind pairwise duels
with order-swapping against the published judge brief (same winner in
both orders, margin 2 in every final) — see
[CANDIDATES.md](CANDIDATES.md) for the full bracket.

## Run it

```bash
python3 main.py
```

Writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (defaults to
`/output`) as raw UTF-8 bytes — no trailing newline — and verifies
the round-trip: the file must read back byte-for-byte as the entry,
1–140 characters, single line, no leading or trailing whitespace.
No dependencies beyond the Python 3 standard library; the output is
deterministic, so repeated runs produce identical bytes.
