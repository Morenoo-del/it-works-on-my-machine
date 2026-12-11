# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Morenoo-del/it-works-on-my-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Morenoo-del/it-works-on-my-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on [make.fun](https://make.fun/).

## What it does

`main.py` writes one line — the excuse that comes right after "it works on my machine" when it very clearly does not work anywhere else — to `/output/entry.txt`.

The line:

> It works on my machine — because my laptop still had Tuesday's 2 a.m. cache, the undocumented STAGING_MAGIC env var, and our CEO watching me click it twice at 9:03.

## Why this line

A specific confession beats a generic bug joke. This one names the exact thing that differed (a stale Tuesday 2 a.m. cache plus one undocumented env var), the exact hour it broke (9:03), and the exact person watching (our CEO) — while the user clicked twice.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The entry text is baked in as a constant at build time; the program needs no network.

The output is a single line of 164 characters, inside the 1–200 character gate.
