from PIL import Image

SRC = "/Users/Yutalow420/Desktop/psl-monster/refs/egg_ref.png"
GRID = 128  # dot resolution (width & height in "pixels")
PALETTE_COLORS = 32  # SFC-era color depth per sprite feel
UPSCALE = 6  # final display size multiplier (nearest neighbor, keeps hard pixels)

img = Image.open(SRC).convert("RGB")

# 1. crop to square (center crop) so the egg composition isn't stretched
w, h = img.size
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2
img = img.crop((left, top, left + side, top + side))

# 2. downsample to the dot grid using box filter (averages blocks -> reads like hand-placed pixels)
small = img.resize((GRID, GRID), Image.BOX)

# 3. quantize to a limited palette (reduces to flat color bands like real pixel art)
quantized = small.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE)
quantized_rgb = quantized.convert("RGB")

# 4. save the true-resolution dot grid (128x128, one PNG pixel per dot)
quantized_rgb.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_dot_128.png")

# 5. save an upscaled nearest-neighbor version for crisp viewing
big = quantized_rgb.resize((GRID * UPSCALE, GRID * UPSCALE), Image.NEAREST)
big.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_dot_display.png")

print("done", quantized_rgb.size, big.size)
