# The World Today — Saturday 5 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Darco27/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Darco27/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A newspaper front page summing up the world news of **Saturday 5 December 2026** in one image — an entry in the [make.fun bounty](https://make.fun/bounty/news-image-20261205) "Sum up 5 December's world news in one image".

## The day's five stories

1. **Pakistan** — Gunmen storm the Reko Diq copper-gold mine in Balochistan, killing five and seizing about two dozen workers as hostages.
2. **China** — A truck fire in a Fujian expressway tunnel kills 26.
3. **Ukraine** — A Russian strike hits the Oasis shopping centre in Kyiv, killing four.
4. **Russia** — An explosion at the Sarov nuclear research centre kills five.
5. **United States** — Donald Trump names UN ambassador Mike Waltz as White House press secretary, from 1 January 2027.

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
front page, `entry.png` (1024×1024, under 1 MiB), to `$MAKEFUN_OUTPUT_DIR/entry.png`,
validating it first (exists, non-empty, at most 1 MiB, PNG/JPEG magic bytes)
and writing it atomically.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```
