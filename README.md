# high-protein-donut-duel

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/museweilejing923/high-protein-donut-duel/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/museweilejing923/high-protein-donut-duel/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

The entry:

> Pillowy Vanilla Protein Donuts (1 kg flour, about 24 donuts)
> Mix: 1,000 g high-protein flour (13-14% protein), 14 g instant yeast, 120 g sugar, 12 g salt, 4 eggs (200 g), 420 g warm milk (35°C), 90 g soft butter, 5 g vanilla.
> Knead 10-12 min until smooth, stretchy and glossy; rest 10 min, knead 2 min more for an airy crumb.
> Proof covered 60-75 min at 26-28°C until doubled; roll 12 mm thick, cut 8 cm rings, proof 30-40 min until puffy.
> Fry at 175-180°C, 60-75 sec per side until deep golden; drain on a rack 2 min so they stay light, not greasy.
> Glaze A: 200 g icing sugar + 35 g milk + vanilla. Glaze B: 150 g icing sugar + 25 g cocoa + 40 g milk + a pinch of salt.
> Tips: 1) Fry one test donut first: pale means oil too cool, dark too fast means too hot. 2) Never crowd the pot; a temperature drop makes greasy donuts. 3) Glaze while warm, store airtight, reheat 5 seconds to bring back the softness.

905 characters written (904 characters of recipe plus the trailing newline), limit 1000.

This recipe is built to be imagined before it is cooked: pillowy, vanilla-scented rings with a deep golden crust and an airy crumb, finished with either a bright vanilla glaze or a cocoa one. A beginner can follow it without guessing, because every ingredient is weighed, every stage carries a time, and the frying step names both a temperature band and the colour to watch for. The measures are internally consistent for a 1 kg flour batch: 420 g milk plus 200 g egg gives roughly 62% hydration, 14 g instant yeast and two proofs lift the strong flour fully, and the three tips attack the exact failure modes of home frying — greasy crumb, flat rise, and donuts that stale by morning.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the recipe as one constant and validates it before writing anything. `check_length` keeps the text inside the 1000-character gate while rejecting anything too thin to be a full recipe. The ingredient and step tables require the flour weight, yeast, sugar, eggs, milk, butter, salt, and the knead/proof/fry stages. `check_glazes` counts exactly two named glaze variations, and `check_fry_temperature` parses the frying range and rejects anything outside a sane donut band. A passing recipe is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte, so a bad write is caught instead of silently kept. The script uses only the standard library and every run writes identical output.

## Checks

- `check_length` — between 400 and 1000 characters, not blank
- required ingredients — `1,000 g` flour, yeast, sugar, eggs, milk, butter, salt all present
- required steps — Knead, Proof and Fry stages present
- `check_glazes` — exactly two named glazes (Glaze A and Glaze B)
- `check_fry_temperature` — frying range present, ordered, inside 160-190°C
- tip marks — tips `1)`, `2)` and `3)` all present
- output round-trip — written bytes match the recipe exactly
