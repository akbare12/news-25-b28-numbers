# news-25-b28-numbers — The World in Numbers

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b28-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b28-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A numbers-first front page for **Wednesday 25 November 2026**: 50 stories
across 10 regions, led by three big-number heroes.

## The three heroes

1. **20%** — Trump hits 14 partners with new tariffs, China at 20%.
2. **-6.16%** — AI chip selloff sinks the Kospi to 4,697.51 (Samsung
   -9.87%, SK Hynix -11.05%).
3. **1ST** — Shenzhou-24 carries the first foreign astronaut, Muhammad
   Zeeshan Ali of Pakistan, to the Tiangong station.

Below the heroes, a 47-row BY THE NUMBERS table carries every other
story with its figure, region, and a C / R / CL badge.

## How it is built

- `gen.py` renders `entry.png` (1024x640) with Pillow at build time.
- `main.py` is standard-library only: it copies the pre-rendered
  `entry.png` into `MAKEFUN_OUTPUT_DIR` (or a local `out/` fallback)
  and verifies the copy byte-for-byte.
