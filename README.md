# Art pack for the 2d battler: START HERE

You are making pixel art for the owner's Roblox 2D battler. You can't reach the owner's PC or Aseprite, so
everything you need is in this folder. The owner rejected round 1 because it didn't look like the game's existing
art. The point of this pack: new art must look like it came from the same artist.

## Read in this order

1. `1_rules_and_workflow.md`: hard rules, how to work, how to split the job across agents, what to hand over.
2. `2_style_bible.md`: what the game's art looks like and what the owner hates.
3. `3_formats.md`: exact file format, sizes, frames and timing for every kind of sprite.
4. `4_feedback.md`: everything the owner has said about your work so far. Newest at the top.
5. `5_using_codixel.md`: the pixel-art tools in `codixel/` (Node) and this game's overrides for them (no dither!).

## What's here

| Path | What |
|---|---|
| `refs/overview/` | The approved art upscaled: enemies 3x, item icons 4x, area backdrops 2x. Look at these first. |
| `refs/sprites/` | The real sprite sheets at 1x (PNG + JSON), exactly as the game uses them. Zoom in, count pixels, sample colours. This is the ground truth. |
| `refs/hero/` | The hero's base body and some worn-gear layers, for gear jobs only. |
| `palette/` | Endesga 64 (`endesga-64.hex`, one hex per line, and `.gpl`). The ONLY colours allowed. |
| `codixel/` | A pixel-art method and Node library (MIT, by mankidev): palette mapping, cleanup, outlines, bones for animation, sheets. Read `5_using_codixel.md` first. |
| `check_sprites.py` | Run on your output folder before showing anything: `python check_sprites.py <folder> --palette palette/endesga-64.hex`. Checks format, palette, transparency, feet on the ground, icon fill, backdrop rules and speckle noise. |

The checker passes all of the owner's approved enemies and icons. A few older refs use off-palette colours
(`fx_soul_bolt`, `fx_wand_bolt`, `fx_tome_skull`, `bg_forest_calm_mid`) and the brute and boar use older frame
counts. Don't copy those quirks.
