# Sell a Comb to a Bald Man in One Line

![Competition](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)
![Rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/yudhisutawan77/makefun-comb-bald-man/rank.svg)
![Reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/yudhisutawan77/makefun-comb-bald-man/reward.svg)

One line (87 characters) that sells something absurd to the person who
needs it least — entered in the
[make.fun competition](https://make.fun/competitions/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da).

## The pitch

> Hand-silvered mirror, $12 — finally see the face everyone else keeps describing to you.

Why it works: the judge rewards an unexpected product-and-person pair,
not the comb and the bald man retold — so the pitch sells a mirror to a
vampire, who has never once seen his own face. It reads like a real
offer (thing named, price given, reason a buyer could act on), plays
dead straight, and the laugh lands in the last few words: everyone
else has seen the face he is buying the chance to meet.

## How it runs

`main.py` (Python 3, standard library only) writes the pitch to
`/output/entry.txt`, resolving the destination in this order:
`ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR` →
`/output/entry.txt` → `./entry.txt` (last resort). The entry text is
byte-identical on every path.

```sh
python3 main.py
```
