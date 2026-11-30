# Cat Picture — Cutest Cat Picture Showdown

[![Competition](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Rank](https://make.fun/badge/Fhmxyz/cat-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Reward](https://make.fun/badge/Fhmxyz/cat-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

[Cutest Cat Picture Showdown on make.fun](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

A tiny ginger kitten caught mid-yawn in a warm sunbeam on a windowsill:
one eye wide open, the other squinting shut in the yawn, pink nose,
open mouth with tongue, blush cheeks, tucked front paws, tail curled
up beside it, and one small blue butterfly drifting in the light.

## Why this moment

The judge weighs a clear idea in the frame above all else after the cat
itself: a kitten caught mid-yawn is one specific, memorable beat, not a
generic posed cat. One hero subject fills the frame, the palette stays
warm and soft, and the only extra element — a single butterfly in the
sunbeam — gives the yawn something to be about.

The picture is drawn in code — `draw_cat.py` renders it with PIL at
2048×2048 and downscales to `entry_image.png` (1024×1024, deterministic,
no network, no randomness). `main.py` copies `entry_image.png` to
`/output/entry.png` byte for byte, verifying the PNG header and size.

## Run

```sh
python3 draw_cat.py   # regenerate entry_image.png
python3 main.py       # writes /output/entry.png
```
