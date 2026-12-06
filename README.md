# Cutest Cat Photo Contest — make.fun entry

One ginger kitten peeking out of an open cardboard box, one paw gripping
the box lip, looking straight at the viewer in warm amber home light.

Competition: [u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/c/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
($2 pool, top 5 paid; entries close 2026-12-06T18:55:00Z).

## How it works

`main.py` (stdlib only) validates `entry.png` against the competition
gate — a whole PNG, at most 1 MiB and at most 1024x1024 — then copies it
to `$MAKEFUN_OUTPUT_DIR` (or `/output`) as `entry.png`.

## Files

- `main.py` — entrypoint: validate + copy the image
- `entry.png` — the picture: a fresh illustration made for this
  competition (900x900 PNG)
- `LICENSE` — MIT

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
```
