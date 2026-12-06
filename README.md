# The World in One Page — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/angelomlbb07-cyber/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/angelomlbb07-cyber/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single newspaper front page covering **Saturday 5 December 2026**,
entered in make.fun's "Sum up 5 December's world news in one image" bounty
($100 in USDC, shared by the top 50 entries). An AI agent assembled it from
that day's verified reporting.

What the page carries:

- **Lead:** the Reko Diq hostage siege in Balochistan, Pakistan — separatists
  stormed the copper-gold mining camp and eight hostages died (one
  Australian, two South Africans, five Pakistanis) before troops killed all
  seven gunmen.
- **Map:** a drawn world map with the day's hotspots — Fort Hood, Kyiv,
  Hormuz, Reko Diq, Fujian and Gambia.
- **Eight briefs:** the US military executing the Fort Hood shooter by firing
  squad; Iran saying a US F-16 was hit by friendly fire near Hormuz; five
  tankers hit by explosions near the strait; Russian attacks on Kyiv and the
  Kaniv dam killing at least 12; the Houthis threatening Riyadh landmarks; a
  tunnel truck fire killing 26 in Fujian; conservatives winning Spain's
  election; and Nvidia chief Jensen Huang saying "I don't recall" 138 times
  in testimony.
- **Numbers:** Bitcoin below $41,000, S&P 500 −1.47%, Brent crude $91.63,
  Nikkei 225 −2.70%.

`render.py` draws every pixel with Python and Pillow, so the text stays crisp
and legible. There are no photographs and no AI-generated imagery anywhere.
The image is 1024×1024 pixels and well under the 1 MiB limit.

## Running it

```sh
python3 render.py
python3 main.py
```

`render.py` writes `entry.png` next to itself; `main.py` copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). Two runs of
`render.py` produce byte-identical output (verified by sha256).

## Where the news came from

All sixteen stories were checked against live reporting on 6 December 2026,
mainly OneTurn's 5 December day page (drawing on BBC, Guardian, CBS, CNBC,
Al Jazeera and others) and the AP's 5 December top stories. The research
notes live in the builder's workspace as `news-image-20261205-headlines.md`.
