# Rules and workflow

## Hard rules

1. **Match the existing art.** Before drawing, open the 2-3 closest sprites in `refs/sprites/` at 1x and zoomed in.
   Note their outline colour, shade count, highlight placement and proportions. New art is judged side by side.
2. **Endesga 64 only.** Every opaque pixel is one of the 64 colours exactly.
3. **Hard pixels.** Alpha 0 or 255 only. No anti-aliasing, blur, gradients, glow halos, dithering or resampling.
   Draw at 1x on the exact canvas. Never draw big and scale down.
4. **Exact names, sizes, frame counts and timing** from `3_formats.md` and the job. Wrong numbers = the sprite
   doesn't show in the game.
5. **Run `check_sprites.py`** on everything. Fix every FAIL; fix every warn unless you can say why.
6. **Show, don't claim.** Every time you show work, put it next to the closest approved sprite at the same zoom
   (2x-4x, nearest neighbour). If it doesn't look like it belongs in the same game, fix it first.
7. **Test before mass-producing.** For each new kind of art, make ONE, show it, wait for the owner's yes.

## Drawing loop

1. Read the job and the matching section of `3_formats.md`.
2. Open the closest refs. Note: canvas, ground line, outline colour, 3-4 shades per material, highlight spot.
3. Block the silhouette in one flat colour. It must read at 1x before any detail.
4. Outline, then 3-4 tone shading from the top-left light, then one bright highlight per material.
5. Animate from key poses: copy frame 1, change only what moves. Still parts stay pixel-identical.
6. Run the checker, compare at 1x and 2x next to the refs, fix, repeat.

## Splitting across agents

Every agent drifts toward its own style, and that drift got round 1 rejected.

1. **One lead agent** makes the test sprites with the owner. Nothing runs in parallel before the owner approves.
2. **After approval**, split by KIND of art, not by area (for example: enemy idles / enemy attacks and hits /
   icons / backdrops / effects and UI). Every agent gets this whole folder plus the approved tests as its main ref.
3. Each agent runs the checker and the side-by-side check on its own output.
4. **The lead does a consistency pass**: all new sprites of one kind on one sheet next to the approved refs, same
   zoom. Anything that stands out (outline weight, saturation, size, detail) gets redrawn.
5. Show the owner the consistency sheets, not a pile of separate images.

Use the strongest model and reasoning you have for the lead and the tests.

## Handing over

- All `<name>.png` + `<name>.json` in one flat folder.
- `report.md`: a table of name | size | frames | frame_ms | checker result, plus per enemy: head row, chest x,y,
  one hex for hit debris; per ranged weapon cast: the launch point x,y.
- The consistency sheets.
