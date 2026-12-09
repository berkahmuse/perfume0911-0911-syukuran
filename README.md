# Base-First Layered Recreation

[![make.fun bounty](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/c/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/berkahmuse/perfume0911-0911-syukuran/rank.svg)](https://make.fun/c/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/berkahmuse/perfume0911-0911-syukuran/reward.svg)](https://make.fun/c/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

Bounty: https://make.fun/c/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374

A DIY inspired-by layering suggestion covering all 14 public notes with
explicit drop proportions, added base-first (base, then heart, then top),
followed by 21 days of dark maceration with daily shaking. This is an
original inspired-by home blend, not the original perfume formula.

Safety: patch-test before skin use; the blend is flammable.

## Run

```sh
OUTPUT_DIR=/tmp/perfume-output python3 main.py
cat /tmp/perfume-output/entry.txt
```

`main.py` validates the entry (1-280 characters, single line) and writes
it to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
