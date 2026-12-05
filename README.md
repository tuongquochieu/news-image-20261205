# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/tuongquochieu/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/tuongquochieu/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**The World, Today — Saturday 5 December 2026.** One square front page that sums up the
world's news of 5 December 2026: a dated masthead, a lead story carried by its toll
figure, four secondary stories with place labels, a warnings band, and a ticker.
Code-rendered type only — no photos — legible at thumbnail size.

## Feature ledger

| Slot | What the image shows | Source (first reported 5 Dec 2026, some zone) |
|---|---|---|
| Lead — KYIV | At least 2 dead, 12 wounded incl. two 16-year-olds, as ballistic missiles hit Kyiv a fourth straight day; public broadcaster Suspilne's HQ damaged, no staff hurt | The Straits Times / Reuters overnight report; LIGA.net (4th consecutive day, 2 killed, 12 injured, Suspilne office damaged); Times Now, updated 5 Dec 03:14 IST |
| NEW YORK | Bitcoin sinks below $50,000 as AI encryption fears rout crypto; $49,752 Friday, lowest since Aug 2024 | WSJ (LSEG data, −7.4% to $49,752); Investopedia; Korea Herald, published 5 Dec 08:32 KST |
| CLIMATE | Strongest El Niño since 1950 peaks Dec–Jan (WMO); November first month above +2°C on record | WMO via Daily Star / Phys.org, 4 Dec, carried into 5 Dec coverage; Copernicus data via AFP |
| BEIRUT | Grenade and gun attack wounds soldiers amid Hezbollah protests; army investigating, “Friday of Rage” | Al Jazeera, 4–5 Dec (3 soldiers injured in Friday's attack); Arab News (4th day of clashes) |
| GENEVA | Sindarov holds 5.5–3.5 lead after wild 41-move Game 9 draw with Gukesh; five games left | Sportstar, updated 5 Dec 00:37 IST; Chess.com Game 9 report |
| Warnings | Gaza: UN — floodwater threatens 1.4m people in tents. Kyiv: UN — three days of strikes among the most intense since 2022 | UN OCHA / UNifeed (1.4m in tents and makeshift shelters); UN Human Rights Monitoring Mission via 4 Dec reports |
| Ticker | SpiceJet pauses scheduled flights 5–10 Dec (charters continue); Kim concludes first state visit to China in 44 years; Kano FEPSGA Games open today (scheduled, 8,000+ expected); Beijing short-course swimming worlds' final weekend (1–6 Dec, scheduled) | NDTV / Hindu BusinessLine (SpiceJet pause 5–10 Dec, resume 11 Dec); CNA + Wikipedia visit record (1–3 Dec, 8th Kim–Xi meeting, first state visit since 1982); FEPSGA + Beijing event listings (scheduled) |

Faithfulness rules applied: confirmed floor with “at least” for the Kyiv toll;
forecasts attributed (WMO); scheduled events marked “scheduled”; Friday market
figures dated; no shooter named for any attack the sources leave unattributed.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/entry.png
python3 render.py                                     # re-renders entry.png (Pillow)
```

`main.ts` (Node 22, standard library only) copies the `entry.png` beside it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and reports on stderr any
picture-gate limit the image is past (size, PNG/JPEG dimensions). The image is
1024×1024 and under 1 MiB; two runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=8vzspz7p&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
