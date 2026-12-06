# The World in One Image — 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/bukler/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/bukler/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for make.fun's
[“Sum up 5 December's world news in one image”](https://make.fun/bounty/news-image-20261205)
bounty — a $100 pool shared by the top 50 entries.

## The picture

`entry.png` is one 1024×1024 PNG summing up Saturday 5 December 2026:
**28 verified stories in 12 sections** — North America, Latin America,
Western Europe, Eastern Europe, Middle East, Africa, South Asia, East
Asia, Southeast Asia, Oceania, Sport, and UN & World. Three lead stories
sit on top (the Fort Hood execution, the Gulf escalation, MI6's
600,000-killed figure), the rest are filed by region below, and a
by-the-numbers strip closes the page.

Every story on the picture is dated **5 December 2026**. Nothing from
4 December or earlier is on it: the US jobs report, Friday's market
sell-off, the joint Ukraine-talks statement, the F-16 crash itself and
the other Dec 4 events that dominated Dec 5 coverage were all left out
on purpose. Six research items were dropped as single-sourced or
unconfirmed — the AI-encryption safeguards story, the Philippines ASEAN
extradition ratification, the China satellite-weapon test, the Punjab
arrests, the "56 dead" Reko Diq video claim, and Ukraine's "Operation
Whale" gains.

## Running it

```sh
python3 main.py        # writes /output/entry.png
```

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` to `/output/entry.png`, so two runs write identical
bytes. `render.py` (stdlib + Pillow) rebuilds `entry.png` from the
story table it holds, deterministically — card heights are measured
from the wrapped text, so the layout never overflows.

## Where the stories come from

AP, Reuters, AFP, Al Jazeera, CNN, The Hindu, Kyiv Independent, Gulf
News, GMA News, The Straits Times, Arab News, and The Manila Times —
listed in the sources line at the foot of the picture.
