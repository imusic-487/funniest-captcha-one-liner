# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/imusic-487/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/imusic-487/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only, deterministic, no network)
writes one line — the single funniest thing a CAPTCHA challenge could say
to a human proving they are not a robot — to `/output/entry.txt`.

The line, in the CAPTCHA's own polite, suspicious, faintly smug voice:

> You've clicked every traffic light correctly. Suspiciously correctly. Please prove you're human by failing at something.

## Run

```sh
python3 main.py
```

It writes to `$MAKEFUN_OUTPUT_DIR` (default `/output`), falling back to
`output/entry.txt` next to the script if that directory cannot be written.
Before writing it self-checks the gate: the line must be non-blank, a single
line, and 1–200 characters.
