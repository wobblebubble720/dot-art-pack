"""Checks sprite sheets against the 2d battler's format and style rules before they go to the owner.

Usage:  python check_sprites.py <folder>            (checks every <name>.png + <name>.json in the folder)
        python check_sprites.py <folder> --palette palette/endesga-64.hex

FAIL = the game can't use it or it breaks a hard rule (fix it). WARN = differs from how the approved art is built
(fix it unless you have a reason). The NOISE number is the share of opaque pixels that match none of their four
neighbours: approved enemies sit at 3-10 %; above 12 % an enemy looks speckled ("AI-looking").
Needs Pillow.
"""
import json
import os
import sys

from PIL import Image

GAP = 2
RULES = {  # prefix/suffix -> (w, h or None for any, frames, frame_ms)
    "enemy_*_idle": (None, None, 4, 140),
    "enemy_*_attack": (None, None, 5, 80),
    "enemy_*_hit": (None, None, 2, 90),
    "item_*": (32, 32, None, None),  # some icons shimmer: any frame count / timing
    "bg_*": (256, 192, 1, 100),
    "menu_*": (40, 40, 1, 100),
    "chest_*": (40, 40, 4, 160),
    "npc_*": (88, 60, 2, 650),
}
ENEMY_SIZES = {(64, 56), (64, 72), (64, 80), (96, 96), (112, 80), (112, 112), (128, 112)}


def load_palette(path):
    with open(path) as f:
        return {tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in (l.strip() for l in f) if h}


def rule_for(name):
    for pat, r in RULES.items():
        pre, _, suf = pat.partition("*")
        if name.startswith(pre) and name.endswith(suf):
            return pat, r
    return None, None


def noise(frame):
    w, h = frame.size
    px = frame.load()
    opaque = lonely = 0
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c[3] == 0:
                continue
            opaque += 1
            same = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                xx, yy = x + dx, y + dy
                if 0 <= xx < w and 0 <= yy < h and px[xx, yy] == c:
                    same = True
                    break
            if not same:
                lonely += 1
    return lonely / opaque if opaque else 0.0


def check(folder, name, palette):
    fails, warns, info = [], [], []
    png, js = os.path.join(folder, name + ".png"), os.path.join(folder, name + ".json")
    if not os.path.exists(js):
        return [f"no {name}.json next to the PNG"], [], []
    try:
        meta = json.load(open(js, encoding="utf-8"))
    except ValueError as e:
        return [f"JSON does not parse: {e}"], [], []
    for k in ("name", "frame_w", "frame_h", "frames", "frame_ms"):
        if k not in meta:
            fails.append(f"JSON is missing '{k}'")
    if fails:
        return fails, warns, info
    if meta["name"] != name:
        fails.append(f"JSON name '{meta['name']}' does not match the file name")
    fw, fh, frames = meta["frame_w"], meta["frame_h"], meta["frames"]
    im = Image.open(png)
    if im.mode != "RGBA":
        warns.append(f"PNG mode {im.mode}, expected RGBA")
    im = im.convert("RGBA")
    n = len(frames)
    want_w = n * fw + (n - 1) * GAP
    if im.size != (want_w, fh):
        fails.append(f"sheet is {im.size[0]} x {im.size[1]}, expected {want_w} x {fh} ({n} frames in one row, {GAP} px gaps)")
    for i, f in enumerate(frames):
        if (f.get("x"), f.get("y"), f.get("w"), f.get("h")) != (i * (fw + GAP), 0, fw, fh):
            fails.append(f"frame {i + 1} rect {f} should be x={i * (fw + GAP)}, y=0, w={fw}, h={fh}")
            break
    if meta.get("sheet_w") not in (None, want_w) or meta.get("sheet_h") not in (None, fh):
        fails.append("sheet_w / sheet_h in the JSON don't match the PNG")
    if fails:
        return fails, warns, info

    px = im.load()
    semi, off = 0, set()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if 0 < a < 255:
                semi += 1
            elif a == 255 and palette and (r, g, b) not in palette:
                off.add("#%02x%02x%02x" % (r, g, b))
    if semi:
        fails.append(f"{semi} semi-transparent pixels (alpha must be 0 or 255: no anti-aliasing, no soft edges)")
    if off:
        fails.append(f"{len(off)} colours not in Endesga 64, e.g. {', '.join(sorted(off)[:6])}")
    for i in range(n - 1):
        x0 = i * (fw + GAP) + fw
        if any(px[x, y][3] for x in range(x0, x0 + GAP) for y in range(fh)):
            fails.append(f"the gap after frame {i + 1} has drawn pixels")
            break

    cells = [im.crop((i * (fw + GAP), 0, i * (fw + GAP) + fw, fh)) for i in range(n)]
    for i, c in enumerate(cells):
        if c.getbbox() is None:
            fails.append(f"frame {i + 1} is empty")

    pat, rule = rule_for(name)
    if rule:
        w, h, nf, ms = rule
        if w and (fw, fh) != (w, h):
            fails.append(f"{pat} must be {w} x {h}, this is {fw} x {fh}")
        if nf and nf != n:
            warns.append(f"{pat} is normally {nf} frames, this has {n}")
        if ms and ms != meta["frame_ms"]:
            warns.append(f"{pat} is normally {ms} ms, this is {meta['frame_ms']} ms")
    if name.startswith("enemy_"):
        if (fw, fh) not in ENEMY_SIZES:
            warns.append(f"unusual enemy canvas {fw} x {fh} (used: {', '.join('%dx%d' % s for s in sorted(ENEMY_SIZES))})")
        # idle and hit stand on the ground every frame; an attack may leave it after its wind-up (frame 1)
        grounded = cells[:1] if name.endswith("_attack") else cells
        for i, c in enumerate(grounded):
            bb = c.getbbox()
            if bb and bb[3] != fh:
                fails.append(f"frame {i + 1}: feet are not on the bottom row (lowest drawn row {bb[3] - 1}, should be {fh - 1})")
                break
        bb = cells[0].getbbox()
        if bb:
            info.append(f"head row {bb[1]}")
    if name.startswith("item_"):
        bb = cells[0].getbbox()
        if bb and max(bb[2] - bb[0], bb[3] - bb[1]) < 24:
            fails.append(f"icon only fills {bb[2] - bb[0]} x {bb[3] - bb[1]} px: it must fill about 26-30 px of the 32")
    if name.startswith("bg_"):
        a = cells[0].getchannel("A")
        if name.endswith("_sky") and a.getextrema()[0] < 255:
            fails.append("the sky layer must be fully opaque")
        if name.endswith("_ground"):
            band = a.crop((0, 154, 256, 192))
            if band.getextrema()[0] < 255:
                fails.append("the ground layer must be opaque from row 154 to the bottom")
        left = [cells[0].getpixel((0, y))[3] > 0 for y in range(fh)]
        right = [cells[0].getpixel((fw - 1, y))[3] > 0 for y in range(fh)]
        mism = sum(l != r for l, r in zip(left, right))
        if mism > fh // 10:
            warns.append(f"left and right edges differ in {mism} rows: check it tiles seamlessly")
    if name.startswith(("menu_", "npc_")):
        for i, c in enumerate(cells):
            bb = c.getbbox()
            if bb and (bb[0] == 0 or bb[2] == fw or bb[1] == 0):
                warns.append(f"frame {i + 1} touches the left, right or top edge (cut off?)")
                break

    colours = {rgba[:3] for c in cells for _, rgba in (c.getcolors(fw * fh) or []) if rgba[3]}
    nz = max(noise(c) for c in cells)
    info.append(f"{len(colours)} colours")
    info.append(f"noise {nz * 100:.0f} %")
    # measured on the approved art: enemies 3-10 %, menu buttons 5-18 %, the merchant 11 %. Icons (busy at 32 px),
    # effects and backdrops vary too much for a limit, so they only report it.
    for prefix, limit in (("enemy_", 0.12), ("npc_", 0.20), ("menu_", 0.20)):
        if name.startswith(prefix) and nz > limit:
            warns.append(f"noise {nz * 100:.0f} %: speckled; merge single pixels into 2+ px clusters "
                         f"(approved {prefix}* art stays under {limit * 100:.0f} %)")
    return fails, warns, info


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    folder = args[0]
    pal_path = args[args.index("--palette") + 1] if "--palette" in args else os.path.join(os.path.dirname(os.path.abspath(__file__)), "palette", "endesga-64.hex")
    palette = load_palette(pal_path) if os.path.exists(pal_path) else None
    if palette is None:
        print("(no palette file found: colours not checked)")
    names = sorted(f[:-4] for f in os.listdir(folder) if f.endswith(".png"))
    bad = 0
    for name in names:
        fails, warns, info = check(folder, name, palette)
        status = "FAIL" if fails else ("WARN" if warns else "ok  ")
        bad += bool(fails)
        print(f"{status} {name}  ({', '.join(info)})" if info else f"{status} {name}")
        for m in fails:
            print("     FAIL " + m)
        for m in warns:
            print("     warn " + m)
    print(f"\n{len(names)} sprites, {bad} failing")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
