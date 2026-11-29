[![make.fun](https://make.fun/badge/news-image-20261128)](https://make.fun/bounty/news-image-20261128?utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/rank)](https://make.fun/bounty/news-image-20261128?utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/reward)](https://make.fun/bounty/news-image-20261128?utm_campaign=news-image-20261128)

# 28 November 2026 — The World in One Image

One day, one image: **34 verified world-news stories from Saturday, 28 November 2026**, condensed into a single 1024×1024 infographic.

![28 November 2026 world news in one image](entry.png)

## What's in the image

- **Top stories** — Taiwan's local elections (DPP doubles to 10 of 22 cities and counties; KMT holds Taipei, loses Taichung), Taiwan's nuclear-power referendum, Zelenskyy's BBC interview calling Putin "a killer", the school blast in Afghanistan, Myanmar airstrikes, and the wing-clip at Reagan National.
- **More from the day** — 28 further stories spanning politics, conflict, climate, tech, business and sport: the SpaceX/FCC 1m-satellite approval, Neuralink's FDA trial nod, OpenAI countersuing Apple, GTA VI's PS5 record, Palmeiras' Libertadores win, and more.

Every headline was checked against a published source dated 28 November 2026. The full list with source links is in [DOSSIER.md](DOSSIER.md). Nothing was invented; no link was fabricated.

## How it was made

`entry.png` was drawn from scratch with Python PIL (`gen_image.py`) — a text-infographic layout with a dark navy theme, gold date header, six hero cards and a two-column digest of the rest of the day. `main.ts` (pure Node.js standard library, zero dependencies) copies `entry.png` to the output directory.

## Run it

```bash
node main.ts
# copies entry.png to $MAKEFUN_OUTPUT_DIR (defaults to /output)
```

Verify the output:

```bash
node main.ts
ls -l /output/entry.png
```

## Referral

Built for make.fun — use referral code `d1n6bjq8` when you sign up: https://make.fun/bounty/news-image-20261128?utm_campaign=news-image-20261128

## License

MIT — see [LICENSE](LICENSE).
