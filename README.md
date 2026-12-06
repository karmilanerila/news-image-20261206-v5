# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/karmilanerila/news-image-20261206-v5/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/karmilanerila/news-image-20261206-v5/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)
($100, top 50 paid, deadline 2026-12-08T00:00:00Z).

## The image

**The World in One Day, Hour by Hour** — a 24-hour clock dial pins each of
the day's 29 stories to the hour it broke or was reported, with a dated
story column on each side and the rest of the day below. Every story
carries its time, place and status (CONFIRMED / CLAIM / ONGOING /
REPORTED), and the footer lists the sources.

- 29 stories, 6 continents, 24 hours — times approximate, UTC
- Sources: AP · Reuters · AFP · BBC · Euronews · Kyiv Independent · Al Jazeera
- Lead stories: Kyiv daytime strikes, the F-16 down near Hormuz, Iran's
  tanker-mine claim, the Reko Diq mine siege, the Fujian tunnel fire,
  Gambia's marble vote, the Fort Hood execution, the WBBL final

## How it is built

`draw.py` renders `entry.png` (1024x1024, PNG) from the verified story
list at build time. `main.py` (Python 3.13, standard library only) copies
`entry.png` to the output path, so both graded runs write identical bytes
with no network access.

## License

MIT — see [LICENSE](LICENSE).
