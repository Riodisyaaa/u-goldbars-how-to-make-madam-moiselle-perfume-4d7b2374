# Madam Moiselle DIY Perfume

A short DIY recipe for making Madam Moiselle perfume at home — an original "inspired by" recreation of its scent from the public notes.

[![Bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Riodisyaaa/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![Reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/Riodisyaaa/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Bounty: https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374

## Entry

`main.py` writes one short DIY recipe (≤280 characters) to `/output/entry.txt`:

> Madam Moiselle DIY: 2 drops each orange, mandarin, bergamot, orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, patchouli, vanilla, vetiver, tonka, white musk, opoponax in 10ml perfumer's alcohol. Shake; rest 3 wks dark; strain. Patch-test; never neat; avoid eyes/flame.

The recipe covers all fourteen public notes — top: orange, mandarin, bergamot, orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli, vanilla, vetiver, tonka, white musk, opoponax — with concrete proportions (2 drops of each essential oil in 10 ml perfumer's alcohol), a maceration step (rest 3 weeks in a cool dark place), and safety notes (patch-test first, never use the oils undiluted, keep away from eyes and flame).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output.
