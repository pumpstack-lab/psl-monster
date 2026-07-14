import subprocess
import os
from PIL import Image

REFDIR = "/Users/Yutalow420/Desktop/psl-monster/refs"
CHROMA_SCRIPT = os.path.expanduser("~/.codex/skills/.system/imagegen/scripts/remove_chroma_key.py")

names = ["welfare", "food", "ai", "fortune", "sports", "agri", "comms", "media"]

GRID = 96
PALETTE_COLORS = 32
UPSCALE = 4

for name in names:
    gs_path = os.path.join(REFDIR, f"egg_{name}_gs.png")
    trans_path = os.path.join(REFDIR, f"egg_{name}_transparent.png")
    if not os.path.exists(gs_path):
        print("MISSING greenscreen for", name)
        continue

    # chroma key removal
    subprocess.run([
        "python3", CHROMA_SCRIPT,
        "--input", gs_path,
        "--out", trans_path,
        "--auto-key", "border",
        "--soft-matte",
        "--transparent-threshold", "12",
        "--opaque-threshold", "220",
        "--despill",
    ], check=True)

    # pixelate with alpha preserved
    img = Image.open(trans_path).convert("RGBA")
    alpha = img.split()[3]
    bbox = alpha.getbbox()
    pad = 20
    if bbox:
        l, t, r, b = bbox
        l = max(0, l - pad); t = max(0, t - pad)
        r = min(img.width, r + pad); b = min(img.height, b + pad)
        img = img.crop((l, t, r, b))

    w, h = img.size
    side = max(w, h)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(img, ((side - w) // 2, (side - h) // 2), img)

    small = canvas.resize((GRID, GRID), Image.BOX)
    rgb = small.convert("RGB")
    alpha_small = small.split()[3]
    quant = rgb.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGB")
    quant.putalpha(alpha_small)

    quant.save(os.path.join(REFDIR, f"egg_{name}_sprite_dot.png"))
    big = quant.resize((GRID * UPSCALE, GRID * UPSCALE), Image.NEAREST)
    big.save(os.path.join(REFDIR, f"egg_{name}_sprite_dot_display.png"))
    print("done", name)

print("all eggs processed")
