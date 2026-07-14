from PIL import Image
import os

SRC_DIR = "/Users/Yutalow420/Desktop/psl-monster/refs/bg_genres"
OUT_DIR = "/Users/Yutalow420/Desktop/psl-monster/refs/bg_genres_dot"
os.makedirs(OUT_DIR, exist_ok=True)

GRID_W, GRID_H = 240, 320
PALETTE_COLORS = 48
UPSCALE = 3

names = ["bg_welfare", "bg_food", "bg_ai_core", "bg_fortune", "bg_sports", "bg_agri", "bg_comms", "bg_media"]

for name in names:
    src_path = os.path.join(SRC_DIR, f"{name}.png")
    if not os.path.exists(src_path):
        print("MISSING", src_path)
        continue
    img = Image.open(src_path).convert("RGB")
    w, h = img.size
    target_ratio = GRID_W / GRID_H
    src_ratio = w / h
    if src_ratio > target_ratio:
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))

    small = img.resize((GRID_W, GRID_H), Image.BOX)
    quantized = small.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGB")

    big = quantized.resize((GRID_W * UPSCALE, GRID_H * UPSCALE), Image.NEAREST)
    big.save(os.path.join(OUT_DIR, f"{name}_dot.png"))
    print("done", name)

print("all done")
