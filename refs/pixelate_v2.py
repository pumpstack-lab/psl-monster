from PIL import Image

SRC = "/Users/Yutalow420/Desktop/psl-monster/refs/egg_ref.png"
GRID = 200  # larger dot grid so the monster reads with more background detail
PALETTE_COLORS = 40
UPSCALE = 4

img = Image.open(SRC).convert("RGB")
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2
img = img.crop((left, top, left + side, top + side))

small = img.resize((GRID, GRID), Image.BOX)
quantized = small.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
quantized_rgb = quantized.convert("RGB")
quantized_rgb.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_dot_200.png")

big = quantized_rgb.resize((GRID * UPSCALE, GRID * UPSCALE), Image.NEAREST)
big.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_dot_200_display.png")
print("done", quantized_rgb.size, big.size)
