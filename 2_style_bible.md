# Style bible

The owner: **"simple and good, not AI slop"**, **"genuinely good, not just fine"**. When this page and the refs
disagree, the refs win.

## What the game's art looks like

- **Chunky and bold.** Big simple shapes, clear silhouettes, nothing thin or spindly. Reads at 1x.
- **Dark 1 px outline round everything,** in a dark shade of the material it wraps (dark green round a green slime,
  dark navy round blue metal), not one flat black. A touch lighter on the lit top-left edge.
- **Saturated colour.** Bright greens, cyans, reds, golds. Nothing grey and washed out.
- **3-4 tones per material** in flat clusters: shadow, base, light, plus one bright highlight (near white, or bright
  cyan or yellow on gems and blades). Light from the top-left.
- **Hue-shifted ramps.** Shadows lean blue or purple, highlights lean warm yellow.
- **Character.** Enemies: big heads, big expressive eyes, readable faces (angry brows, teeth, grins, pain when hit).
  Cute-tough, a bit chibi. One or two signature features each (crown, ice spikes, skull belt, glowing eye).
- **Icons fill the tile:** 26-30 px of 32. Weapons: thick handle, big detailed head, 45 degrees, handle
  bottom-left. Helmets, chests, shields face-on.
- **Backdrops bright but calm.** One strong colour identity per area, clear parallax layers, a clean ground band
  where the fighters stand, a mid layer with less contrast than the fighters.
- **Detail where it matters** (face, weapon, gem); big areas stay plain.

## What looks AI-made (the owner can tell)

- Grey, desaturated, muddy colour.
- Thin line shapes; small objects floating in a big empty tile.
- Speckle: many single pixels matching no neighbour. Use 2+ px clusters. (Checker noise: approved enemies 3-10 %.)
- Soft gradients, glows, blur, semi-transparent edges, dithering.
- Pillow shading (dark at every edge, light in the middle).
- Detail everywhere at the same strength.
- Uneven outlines, wobble between frames, mixed pixel sizes.
- Generic look with no personality.

## Animation

- Key poses first; in-betweens only where needed. Volume never changes between frames.
- Still parts stay pixel-identical. Nothing jitters.
- Idle: subtle (1 px breathing bob, a blink, a flicker). Feet never move.
- Attack: wind-up, strike (one smear frame along the arc), 1 px overshoot, settle.
- Loops loop.

## Materials

Metal: hard highlight band, bright lit edge. Leather: soft 2 tones, a seam. Cloth: flat, few folds, no shine.
Gold: yellow base, pale highlight, orange-brown shadow, dark brown outline. Gems and magic: dark rim, saturated
body, one near-white glint. Chain mail: mid-tone ring texture, no inner outline.
