# Formats

## File format (every sprite)

Two files with the same name: `<name>.png` and `<name>.json`. Names: lowercase letters, digits, underscores.

**PNG:** RGBA. All frames in ONE row, left to right, **2 px fully transparent gap** between frames.
Width = frames x frame_w + (frames - 1) x 2. Height = frame_h.

**JSON** (exactly these keys; easiest is to copy one from `refs/sprites/` and edit it):

```json
{
 "name": "enemy_slime_idle",
 "frame_w": 64,
 "frame_h": 56,
 "frames": [
  { "x": 0, "y": 0, "w": 64, "h": 56 },
  { "x": 66, "y": 0, "w": 64, "h": 56 },
  { "x": 132, "y": 0, "w": 64, "h": 56 },
  { "x": 198, "y": 0, "w": 64, "h": 56 }
 ],
 "frame_ms": 140,
 "palette": "endesga-64",
 "sheet_w": 262,
 "sheet_h": 56
}
```

The game shows sprites at whole-number scales (2x in the arena), pixelated.

## The game

Side view. Hero on the LEFT facing RIGHT; one enemy at a time on the RIGHT facing LEFT. They trade blows on a timer.
Stages of 5 waves; wave 5 is a boss; every 20th stage ends on an area boss. Each area has its own backdrop and
monsters. Loot is gear the hero visibly wears.

## Enemies

`enemy_<kind>_idle`, `_attack`, `_hit`, all on the same canvas.

| Sprite | Frames | ms | How the game uses it |
|---|---|---|---|
| `_idle` | 4 | 140 | Loops. |
| `_attack` | 5 | 80 | Holds frame 1 (wind-up); slides the sprite to the hero holding frame 2 (lunge); frame 3 at the hit; 4-5 recover; then hops home in idle. The game does the moving: keep the body roughly in place. |
| `_hit` | 2 | 90 | On each hit (pushed back, pained face). Frame 1 also shows while it dies (tipped over, fading), so it must read as "knocked back". |

- Faces LEFT. Feet on the bottom row in every idle and hit frame; the attack may leave the ground after frame 1.
- Canvases: small 64 x 56 / 64 x 72 / 64 x 80; medium 96 x 96 or 112 x 80 (four-legged); boss 128 x 112. The hero
  is ~98 px tall. The game scales bosses up itself.
- Report per enemy: head row (checker prints it), chest x,y (where hits land), one body hex for hit debris.
- Best refs: `enemy_slime_*`, `enemy_king_slime_*`, `enemy_boar_*`, `enemy_frost_wolf_*`, `enemy_yeti_king_*`,
  `enemy_pharaoh_*`.

## Area backdrops

`bg_<scene>_sky`, `_far`, `_mid`, `_ground`: each 256 x 192, 1 frame, 100 ms. Shown at 2x, bottom-aligned,
repeated sideways: each layer must tile seamlessly.

| Layer | Rule |
|---|---|
| `_sky` | Fully opaque. Report its top-row colour. |
| `_far` | Transparent above; far shapes in the lower half. |
| `_mid` | Transparent; mid shapes, lower contrast than the fighters. |
| `_ground` | Fully opaque from row 154 to 191, nothing much above row 150. Feet stand at ~row 163: keep rows 154-175 plain. |

No characters or text. Refs: `bg_frost_*`, `bg_desert_*`, `bg_volcano_*`, `bg_forest_sunny_*`.

## Item icons

`item_<slot>_<name>` (shields `item_shield_<name>`), 32 x 32, 1 frame, 160 ms. Slots: head, chest, legs, boots,
gloves, weapon, ring. Fill 26-30 px. Weapons 45 degrees, handle bottom-left; the rest face-on. Clearly different from
the other icons of its slot. Report a 2-3 word in-game name.
Refs: `item_head_horned`, `item_weapon_bow`, `item_ring_skull`, `item_lich_ring` (owner: "looks perfect").

## Worn gear (paper-doll layers): only when the job asks, after the icon is approved

- Body: `refs/hero/hero_base_idle` (4 frames, 160 ms), `_cast` (4, 90 ms), `_swing` (6, 70 ms). 160 x 112, faces
  RIGHT, feet centred at x = 48, ~98 px tall.
- Each item is a FULL-CANVAS layer, transparent except the item, drawn exactly over the body in each frame:
  `lay_<icon name without item_>_<anim>`. Same canvas, frames and ms as the body anim.
- FRONT arm (screen right, raised, open palm) carries the shield. REAR arm (screen left, fist at hip) holds the
  weapon and strikes.
- "Sit perfectly": helmet ON the head, chest over torso, shoulders and upper arms, gloves on BOTH hands every frame,
  boots on both feet, legs waist to ankle. Leave pixels out where a limb is in front.
- Draw: head, legs, boots -> idle + swing. Chest, gloves -> idle + swing + cast. Shields -> idle + swing (along the
  whole front forearm; round 34-38 px, heater ~34 x 42, kite ~34 x 54, tower ~38 x 62). Melee weapons -> idle +
  swing. Ranged weapons -> idle + cast (business end at the enemy on cast frame 2; report that point). Nothing else:
  the owner makes the rest with scripts.
- Refs: everything in `refs/hero/`.

## Effects

`fx_<name>`, transparent. Projectiles 32 x 20, 4 frames, 70 ms, flying RIGHT. Impacts 32 x 32 to 64 x 64, 4-7
frames, 50-60 ms, played once, ending empty. Pillars and auras up to 64 x 176, 6-12 frames, 60-70 ms. Near-white
core, saturated body, darker rim, chunky particles, no soft glow. Refs: `fx_fireball`, `fx_explosion`, `fx_slash`.

## UI and NPCs

Menu buttons `menu_<name>` 40 x 40, 1 frame. Small icons `icon_<name>` 16 x 16 (very simple), or 24 / 32. Shop chests
`chest_<name>` 40 x 40, 4 frames, 160 ms (a glint, the lid lifts 1 px on frame 3). NPCs `npc_<name>` 88 x 60,
2 frames, 650 ms, on the bottom row, on the RIGHT facing LEFT. Refs: `menu_shop`, `icon_gem`, `chest_gem`,
`npc_merchant`.
