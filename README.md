# news-image-20261205 — The World in One Day

[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/VeeGee27/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/VeeGee27/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

One image summing up the world's news of **Saturday 5 December 2026**:
35 dated stories — 3 heroes, 11 illustrated mids and 21 briefs — across
6 regions, with a numbers strip, a UTC timeline, a story-locator map and a
date-check box listing the big stories deliberately left out for happening
on another day.

## The day in brief

- A US F-16 crashes near the Strait of Hormuz; the pilot is rescued by a
  drone boat, in "great shape".
- The Gambia votes: 1.15m voters cast marbles as President Barrow seeks a
  third term.
- A Houthi ballistic missile aimed at Riyadh is intercepted — the third
  night in a row.
- Militants storm Barrick's Reko Diq camp in Balochistan and take hostages;
  a rescue is under way.
- The Supreme Court clears the way for the Fort Hood firing squad — the
  first US military execution since 1961.
- Russia launches 71 drones at Ukraine overnight; the EU frees €1.79bn for
  SAMP/T air defence.

## How it was built

Every story was dated to its original source (Reuters, AP, AFP, Guardian,
BBC, BLS, Kyiv Independent, TechCrunch and the rest) — nothing here comes
from an aggregator's date. Verification tags on every card: CONFIRMED means
two or more outlets, REPORTED means a single outlet. The image is drawn
editorial artwork (PIL); `main.py` is stdlib-only and copies the
pre-rendered `entry.png` to the output directory, byte-verified.

Revision fix (2026-12-06): the map caption used to sit on the DATE CHECK
box's top border; the map is now 10 px shorter so the caption ("24 pins,
numbered by story") clears the border by 9 px, and the caption wording no
longer claims pins are numbered 1–24. Brief 26 was trimmed to one line
("3rd-place match"), and the hero suns, the Gambia flag, the Riyadh burst
and the Fort Hood flag were moved clear of their pills and number circles.

## Files

- `entry.png` — the 1024×1024 entry image (≤ 1 MiB)
- `main.py` — stdlib-only entrypoint; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (or `/output`)
- `LICENSE` — MIT
