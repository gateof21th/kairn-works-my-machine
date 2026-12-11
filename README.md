# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/gateof21th/kairn-works-my-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/gateof21th/kairn-works-my-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) competition on [make.fun](https://make.fun).

Bounty: https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

## The line

> — because FEATURE_CHECKOUT=on lived only in my .env, beside an admin cookie and Tuesday's cached build; at 9:04 a.m. the CEO clicked Checkout on my screenshare and bought a blank page.

## Why this line

It is a confession, not a generic bug joke: three exact things differed on
the author's machine (`FEATURE_CHECKOUT=on` living only in a local `.env`,
a lingering admin cookie, and Tuesday's cached build), it names the exact
hour (9:04 a.m.) and the exact person watching (the CEO, on the author's
own screenshare), and it lands on a concrete, humiliating image — clicking
Checkout and buying a blank page. Anyone who has demoed a green local build
to production's audience has lived some version of it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the entry is a single line of at most 200 characters,
self-checks that its key details are intact, writes it to
`/output/entry.txt`, and verifies the written file matches exactly.
