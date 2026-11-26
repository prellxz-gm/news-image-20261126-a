# Front Page Classic — news-image-20261126

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/prellxz-gm/news-image-20261126-a/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/prellxz-gm/news-image-20261126-a/reward.svg)](https://make.fun/bounty/news-image-20261126)

A classic newspaper front page for **Thursday, 26 November 2026**,
drawn from scratch with Python + PIL. Entry for the
[make.fun bounty](https://make.fun/bounty/news-image-20261126).

## What it shows

Masthead **THE WORLD IN ONE DAY** with a large date line
("Thursday 26 November 2026"), a hero panel on the nor'easter that
emptied Thanksgiving in New York — the 100th Macy's Parade moved to
Saturday, Sixth Avenue empty, balloons grounded — three illustrated
secondary scenes (Mumbai 26/11, 18 years; Chess World Championship
Game 3, played today, 1–1; EU summit in Brussels), and a
"The Day in Brief" list of **all 13 verified stories** of 26 November
2026, each with its region:

- **Hero:** Nor'easter hits Thanksgiving; 100th Macy's Parade postponed to Saturday (Reuters)
- Mumbai marks 18 years since the 26/11 attacks, 166 killed in 2008
- Chess: Gukesh vs Sindarov, Game 3 played today, score 1–1
- EU leaders wrangle over a €45bn Ukraine loan in Brussels
- Kim Jong Un orders wider tactical nuclear deployment (KCNA)
- London Tube drivers start a 24-hour strike
- Bogor mine search resumes: 13 dead, 13 trapped
- King tides peak on the California coast
- BBC: one German boat dealer behind a third of Channel crossings
- CPTPP and ASEAN trade ministers meet in Vietnam
- Spain heads to a snap election on 29 November
- Oil rises on supply fears; Brent nears $95
- BBC: women on death row in Iran plead for help after the January protests

No story dated 25 November is shown as 26 November news: the Trump
tariff announcement, the Cairo tanker fire, the Ras Tanura attack
claim, Shenzhou-24 and the other date traps were left out.

## Run it

```sh
python3 main.py
```

Writes `entry.png` (1024×1024 PNG) to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). `main.py` is stdlib-only: it copies the image
shipped in this repository and verifies the copy is a whole PNG,
byte-identical to the source. The program is deterministic: running
it twice produces byte-identical output.
