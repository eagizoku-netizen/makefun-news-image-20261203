[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/eagizoku-netizen/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/eagizoku-netizen/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# Thursday 3 December 2026 — World News in One Image

One 1024×1024 image summing up the world news of Thursday 3 December 2026,
drawn entirely in code with PIL. Entry for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

## The six stories

1. **Iran** — A tanker struck a mine and caught fire in the Strait of Hormuz,
   Iran's Revolutionary Guard navy said. *(Reuters)*
2. **Ukraine** — Russian drone strikes around Kyiv killed at least 6 people
   and injured 53, a third straight day of attacks; a shopping centre was
   hit. *(Kyiv mayor / governor)*
3. **Markets** — Bitcoin fell about 14% in a day to below $55,000, its lowest
   since September 2024; the crypto market fell below $2 trillion.
   *(Reuters / CoinMarketCap)*
4. **Israel** — Eisenkot moved closer to replacing Netanyahu as prime
   minister, as an ally broke ranks over an Arab-party coalition.
   *(Just Security)*
5. **Nepal** — Nepal legally declared about 4,000 people missing in the
   August floods dead: 3,292 Nepalis and 623 foreigners from 19 countries.
   *(AP)*
6. **France** — 2026 is France's hottest year on record, averaging 15°C.
   Heatwaves killed about 8,000 people; fires burned about 100,000 hectares.
   *(Météo-France / Reuters)*

## How it works

- `make_image.py` draws `news.png` with PIL (no AI-generated imagery, no
  randomness — running it twice gives byte-identical output).
- `main.py` (Python standard library only) validates `news.png` — PNG
  signature, every chunk's CRC, 1024×1024, at most 1 MiB — and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `./out/entry.png`).

```sh
python3 make_image.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
