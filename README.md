# THE GLOBAL HERALD — 26 November 2026

An entry for the make.fun bounty **news-image-20261126**: sum up 26 November's world news in one image.

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/ham919390/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/ham919390/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

![THE GLOBAL HERALD front page, Thursday, November 26, 2026](entry.png)

## The front page

**THE GLOBAL HERALD**, Thursday, November 26, 2026 — Thanksgiving Day Edition.

- **Lead story:** *Trump unveils new tariffs on 14 trading partners* — the US president announced a new round of tariffs, accusing partners of flooding global markets with excess industrial output; allies including India and European leaders pushed back. (Sources: SCMP, Saudi Gazette, Dunya News, Economic Times)
- **Britain:** UK net migration falls to 77,000 — lowest in nearly 30 years. (SCMP, NDTV)
- **Egypt:** 31 killed as a fuel truck blaze engulfs Cairo's Ring Road highway. (Saudi Gazette, SCMP)
- **Gaza:** Israeli strike kills a Hamas official and family. (NDTV, Saudi Gazette)
- **Thanksgiving:** Macy's 100th Thanksgiving Day Parade postponed as New York braces for a huge storm. (SCMP)
- **Inside:** US court blocks the birthright citizenship order; a FedEx jet overshoots the Miami runway; SpaceX cleared for a million satellites.

## How it was made

`main.py` draws the whole front page with Pillow — masthead, dateline, market ticker, lead headline, a hand-drawn illustration panel (globe, rising tariff bars and an upward arrow), two-column lead text, three secondary stories, weather / Thanksgiving / inside boxes and a footer. No external images are used anywhere.

Run it with:

```sh
python3 main.py   # produces entry.png
```
