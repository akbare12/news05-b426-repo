# Saturday 5 December 2026 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b426-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b426-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up Saturday 5 December 2026: 31 numbered stories,
13 illustrated panels, a seven-number KPI strip, a schematic world map
with pins matching the panel numbers, an ALSO list, and a DATE CHECK box
naming nearby stories deliberately excluded as not from 5 December.
Every story carries a confidence label: CONFIRMED, REPORTED, or CLAIM.

`gen.py` renders `entry.png` (1024x1536) with Pillow at build time.
`main.py` is standard-library only and copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `out/`), so it runs unchanged in the
grader image. Rendering is deterministic: same input, same PNG.
