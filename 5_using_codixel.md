# Using codixel (the pixel tools in `codixel/`)

`codixel/` is an MIT-licensed pixel-art skill by mankidev (https://github.com/mankidev/codixel): `SKILL.md` is the
method, `core/pixel.js` is a Node library with real tools. You have a cloud computer with Node: **use these tools
instead of writing your own image code.** Read `codixel/SKILL.md` fully, but where it and this game's rules
disagree, THIS PAGE WINS.

Load it: `const P = require("./codixel/core/pixel.js")`. Tested on this game's sprites: it loads them, maps colours to
Endesga 64, and the approved slime passes `P.edgeCheck` with zero flaws.

## Overrides for this game (these beat SKILL.md)

1. **No dither. Ever.** SKILL.md says to dither a thin strip where two colour bands meet. This game uses flat bands
   with no dither. Always `P.quantize(buf, n, { palette: ENDESGA, dither: false })`; never use `P.band` / `P.field`
   dither strips or `P.blob` soft circles. Checker noise for enemies must stay under 12 %.
2. **Endesga 64 only.** Load `palette/endesga-64.hex` and pass it as the palette to every `P.quantize`:
   ```js
   const ENDESGA = require("fs").readFileSync("palette/endesga-64.hex", "utf8").trim().split(/\s+/)
     .map(h => [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)));
   ```
3. **Always an outline.** SKILL.md makes the outline optional; here every sprite has one. Finish with
   `P.selout(P.rimLight(buf, ramp), lit, shade)` using colours from the sprite's own ramp, never pure black.
   `selout` grows the buffer by 2 px: draw on a canvas 2 px smaller than the target, or crop back after.
4. **The game's sheet format.** `P.pack(frames, { pad: 2 })` gives exactly one row with 2 px gaps. Then write the
   JSON from `3_formats.md` yourself, and run `check_sprites.py`.
5. **The owner's approved sprites are the style reference, not material to pixelate.** Compare against them at the
   same zoom on every `P.sheet`. Don't download images from the web to pixelate; if a creature needs a reference
   image, ask the owner.
6. **Match the game's look, not "realistic".** Chunky, saturated, expressive (`2_style_bible.md`). Use
   `P.hueRamp` for ramps, but keep the game's strong saturation.

## What to use it for

| Job | Tools |
|---|---|
| Animate an enemy (idle bob, attack lunge, hit flinch) without redrawing every frame | `P.Rig` (bones), `P.ruler` to read joint positions, `P.ease` curves, then `P.pack` |
| Clean a sprite | `P.cleanup` (stray pixels), `P.smoothEdge` (bumps, nubs, holes), `P.edgeCheck` (must be empty) |
| Colour ramps with hue shift | `P.hueRamp`, then snap to Endesga 64 with `P.quantize` |
| Outline and rim light | `P.rimLight`, then `P.selout` |
| Measure before showing | `P.edgeCheck`, `P.colorCount` (no colour over half the object), `check_sprites.py` |
| Show the owner | `P.sheet` with your sprite next to the approved one at the same scale; `P.gif` for motion |

Its checking rules ("Check before you show": be your own strict critic, look at 1x and zoomed, compare with the
previous version) apply in full.
