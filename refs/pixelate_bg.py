from PIL import Image

SRC = "/Users/Yutalow420/Desktop/psl-monster/refs/egg_ref.png"
# Wider crop (not center-square) to capture more of the temple background/pillars
GRID_W, GRID_H = 240, 320  # portrait, matches phone stage aspect roughly
PALETTE_COLORS = 48
UPSCALE = 3

img = Image.open(SRC).convert("RGB")
w, h = img.size

# crop a portrait region keeping full height (background has more side detail near top/bottom)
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
quantized = small.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
quantized_rgb = quantized.convert("RGB")
quantized_rgb.save("/Users/Yutalow420/Desktop/psl-monster/refs/temple_bg_dot.png")

big = quantized_rgb.resize((GRID_W * UPSCALE, GRID_H * UPSCALE), Image.NEAREST)
big.save("/Users/Yutalow420/Desktop/psl-monster/refs/temple_bg_dot_display.png")
print("done", quantized_rgb.size, big.size)
