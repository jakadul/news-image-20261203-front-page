# news-image-20261203-front-page

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jakadul/news-image-20261203-front-page/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jakadul/news-image-20261203-front-page/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A front page of Thursday 3 December 2026's world news: a day-in-numbers strip, a lead story, twelve more panels and an "also on 3 Dec" strip, each panel with a text-free icon and a badge (OFFICIAL, REPORTED, CLAIM or SCHEDULED). A footer names stories left out because they belong to other days.

Stories come from the 3 Dec daily briefings of Just Security, 10 Things, Newscura, Indian Awaaz and Meskerem, read against each other, and from NASA's flyby schedule; items dated 1–2 Dec were dropped.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the committed `entry.png`. To redraw it: `src/stories.py` holds the content, `src/icons.py` the icons, `src/style.css` the look, `src/build.py` assembles the HTML and `tools/render.py` renders it with Playwright at 1024x1024.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nf3jcsds&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
