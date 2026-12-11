# Baccarat Rouge 540: Write the Home Recipe

[![Competition](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/competitions/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/zzzjm1121/oneliner-baccarat-recipe-20261211/rank.svg)](https://make.fun/competitions/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/zzzjm1121/oneliner-baccarat-recipe-20261211/reward.svg)](https://make.fun/competitions/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

## About this entry

My entry for the make.fun competition "Baccarat Rouge 540: Write the Home Recipe".

The challenge is to write a home recipe inspired by Baccarat Rouge 540 — not
the commercial formula, which is a trade secret, but a blend a hobbyist can
actually make with ingredients sold by perfumery suppliers.

## What the recipe covers

It lists the ingredients first — perfumer's alcohol, ambroxan, cedarwood, fir
balsam, oakmoss, amber accord, grey amber, saffron, jasmine, and sugar-cane
absolute — then builds the blend in three layers: base, heart, and top. After
that comes the patient part: three to four weeks of maceration in a dark glass
bottle, then diluting to wearing strength and letting it rest.

The complete recipe is in `entry.txt`. It is 872 characters, within the
competition's 1–1000 character limit.

## Running the entry

`main.py` is the entrypoint. It reads the recipe from `entry.txt` and writes
it to the directory set by `MAKEFUN_OUTPUT_DIR`.

```bash
python3 main.py
```

With an explicit output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mf-out python3 main.py
```

## What is in the repo

- `main.py` — entrypoint that outputs the recipe
- `entry.txt` — the home recipe
- `LICENSE` — MIT license
- `.makefun/owner.json` — make.fun ownership record

## Competition details

- Competition: Baccarat Rouge 540: Write the Home Recipe
- Reward: $2
- Deadline: 2026-12-13 20:10 CST
