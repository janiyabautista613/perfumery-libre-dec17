# Libre-Inspired Kitchen Perfume

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/janiyabautista613/perfumery-libre-dec17/rank.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/janiyabautista613/perfumery-libre-dec17/reward.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A short, beginner-friendly DIY perfume recipe inspired by Libre's public
notes — lavender, mandarin, blackcurrant and petitgrain on top; lavender,
orange blossom and jasmine in the heart; musk, vanilla, cedar and ambergris
in the base. Every ingredient is given in grams for one small 15g bottle,
with simple mixing and maceration steps and a patch-test safety note.

This is an original inspired-by interpretation, not the proprietary formula.

## Run

```bash
python3 main.py
```

Writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set). The entry text is under the 800-character gate.

## Test

```bash
python3 -m pytest tests/ -q
# or, without pytest:
python3 tests/test_entry.py
```

## About

Built for the [make.fun](https://make.fun) bounty
[Kitchen Perfumery: An Inspired-by Libre Recipe](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e).

## License

MIT — see [LICENSE](LICENSE).
