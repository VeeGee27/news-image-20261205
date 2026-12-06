# news-image-20261205 — The World in One Day

[![Bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/VeeGee27/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/VeeGee27/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

One image summing up the world's news of **Saturday 5 December 2026**:
36 dated stories — 3 heroes, 11 illustrated mids and 22 briefs — across
6 regions, with a numbers strip, a UTC timeline, a story-locator map and a
date-check box listing the big stories deliberately left out for happening
on another day.

## The day in brief

- A US F-16 crashes near the Strait of Hormuz; the pilot is rescued by a
  drone boat, in "great shape". The US now probes friendly fire as the
  cause; Iran claims another US jet shot it down.
- The Gambia votes: 1.15m voters cast marbles as President Barrow seeks a
  third term; counting begins as polls close.
- A Houthi ballistic missile aimed at Riyadh is intercepted — the third
  night in a row.
- Militants storm Barrick's Reko Diq camp in Balochistan; eight hostages
  die — three of them foreign — before troops kill all seven gunmen.
- Nidal Hasan is executed by firing squad at Fort Hood, pronounced dead at
  1:17pm CST — the first US military execution since 1961.
- Russia fires 123 drones and 25 missiles at Ukraine; 12 are killed, the
  Kaniv dam is hit, and the EU frees €1.79bn for SAMP/T.
- A SpaceX Falcon 9 lifts NRO spy satellites (NROL-132) from Vandenberg —
  the base's 81st launch of 2026.
- The USWNT beats Mexico 3–1 for third place, Chelsea thrash Liverpool
  3–0, and Conah Walker KOs Alexis Rocha in round 2.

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

v2 (2026-12-06): facts updated to the final Dec 5 outcomes — the Fort Hood
execution was carried out (Hasan dead 1:17pm CST), the Reko Diq siege ended
(8 hostages killed, all 7 gunmen dead), the Kyiv toll is 12 with the Kaniv
dam hit and 123 drones / 25 missiles fired, the US now probes friendly fire
for the F-16, and the Gambia count began as polls closed. Sports briefs were
upgraded from fixtures to results (USA 3–1 Mexico, Walker KO R2, Chelsea
3–0 Liverpool), and a new brief 36 covers the SpaceX NROL-132 launch. The
DATE CHECK now notes the Gambia result falls on Sunday 6 Dec, and the
timeline carries the execution time (19:17 UTC) and the 21:00 UTC launch.
36 stories in total.

## Files

- `entry.png` — the 1024×1024 entry image (≤ 1 MiB)
- `main.py` — stdlib-only entrypoint; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (or `/output`)
- `LICENSE` — MIT
