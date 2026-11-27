[![make.fun — news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/iwan0494/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/iwan0494/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World Today — Thursday, 26 November 2026

One image that sums up the world's news of Thursday 26 November 2026, drawn
as a newspaper front page with exactly six stories:

1. **Kuwait** — a drone attack on a military site kills two Italian technicians; Kuwait blames Iran, Iran denies any role.
2. **Saudi Arabia** — Houthis hit the Jazan refinery; Saudi Arabia strikes back in Yemen.
3. **Ukraine** — Russia and Ukraine trade strikes; Trump urges Putin to pull back.
4. **Gaza** — Israeli strikes kill nine as the ceasefire strains.
5. **United States** — Washington proposes new tariffs on 14 trading partners.
6. **United States** — storms disrupt Thanksgiving travel; the 100th Macy's parade is put off to Saturday.

## How it works

`render_poster.py` draws the front page (`poster.png`, 1024x1024) with PIL —
every pictogram is drawn in code, no photos, no network. `main.py` (Python
standard library only) copies `poster.png` to `/output/entry.png`, so two
runs write byte-identical output.

## Run it

```sh
python3 render_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
