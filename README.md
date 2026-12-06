# Saturday 5 December 2026 — The World in One Day

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261205-blue)](https://make.fun/bounty/news-image-20261205)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![render](https://img.shields.io/badge/render-Python%20%2B%20PIL-orange)](render.py)

An illustrated world front page for **Saturday 5 December 2026**: 29 dated
stories across 6 continents, drawn as a three-layer newspaper page — 3 hero
stories with drawn scenes, 10 medium stories with drawn scenes, 16 numbered
briefs, a pin map keyed to stories 1–13, a "Saturday in numbers" strip, and
a date-check box naming what was deliberately left out because it did not
happen on 5 December.

Every story on the page happened or was first reported on 5 December 2026
(any time zone). Status chips mark how each item is sourced: CONFIRMED
(two or more outlets), OFFICIAL (agency or official data), REPORTED (one
outlet), CLAIM (unverified assertion, labelled as such).

## Run it

```bash
python3 render.py        # writes entry.png (1024x1024, deterministic)
node main.ts             # validates entry.png and copies it to $MAKEFUN_OUTPUT_DIR
```

`render.py` uses only Pillow and Liberation fonts; it asserts that every
text line fits its box and that the page counts (29 stories, 13 scenes)
are true before saving. `main.ts` (Node 22 stdlib) checks the PNG magic,
dimensions and 1 MiB cap, then copies the image to the output directory.

## Feature ledger — story to source

| # | Story | Source |
|---|-------|--------|
| 1 | Russian attacks kill at least 12 across Ukraine | Reuters; Kyiv Post |
| 2 | Reko Diq mine siege ends, 16 dead | Al Jazeera |
| 3 | Storms flood 12 Gaza camps; meningitis warning | Al Jazeera; WHO |
| 4 | Fort Hood gunman executed by firing squad | AP; CNN |
| 5 | Gambia counts marble votes | Al Jazeera; IEC |
| 6 | Houthi missile hits Saudi port pier | Gulf News; AP |
| 7 | Iran says 5 tankers exploded in Hormuz (claim) | Gulf News |
| 8 | Doha Forum urges negotiated solution | Al Jazeera; AA |
| 9 | Stones thrown at Machado convoy | Reuters |
| 10 | Greek tax site down after cyberattack | Greek media |
| 11 | Chelsea beat 10-man Liverpool 3-0 | Reuters; Al Jazeera |
| 12 | Hadjar takes maiden F1 pole in Abu Dhabi | F1; FIA |
| 13 | Nauru orders HIV tests for travellers via Fiji | AFP |
| 14 | Round-the-clock power cuts in Ukraine | Ukrenergo |
| 15 | Attacks reported in 13 Ukrainian regions | PM Koretskyi |
| 16 | Barrick suspends Reko Diq operations | Al Jazeera |
| 17 | Grenades injure 29 ISF in Beirut | Reuters; L'Orient |
| 18 | SpiceJet halts scheduled flights 5–10 Dec | SpiceJet |
| 19 | Bitcoin steadies, closes $45,028 | CoinDesk |
| 20 | Sindarov leads Gukesh 5.5–3.5, rest day | FIDE |
| 21 | Meloni addresses Atreju rally in Rome | Scheduled |
| 22 | US F-16 crash cause disputed in Hormuz | ISW |
| 23 | Houthis threaten Riyadh landmarks | Reported Saturday |
| 24 | Indian tanker Desh Viraat struck, crew safe | India |
| 25 | Gaza hospital arrivals eightfold | Gaza health ministry |
| 26 | Gambia marble count from 21:00 GMT | IEC |
| 27 | Sunday F1 grid: Russell 3rd, Verstappen 4th | FIA |
| 28 | Chelsea's second league win in four days | Reuters |
| 29 | Saudi and Iranian foreign ministers meet | AA |

Left out on date grounds (shown in the page's date-check box): the WMO
El Niño statement (3 Dec), Sydney's 40C peak (4 Dec), KwaZulu-Natal gales
(4 Dec), the Beirut airport-road attack (4 Dec), the Kim–Xi Beijing
meeting (1–3 Dec), and the Nepal flood toll (August).

## License

MIT — see [LICENSE](LICENSE).
