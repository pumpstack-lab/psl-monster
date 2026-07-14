from PIL import Image

SRC = "/Users/Yutalow420/Desktop/psl-monster/refs/egg_only_transparent.png"
GRID = 96  # sprite-sized grid (smaller than bg since it's a small on-screen element)
PALETTE_COLORS = 32
UPSCALE = 4

img = Image.open(SRC).convert("RGBA")

# crop to the egg's bounding box (tight crop, keep some padding) using alpha
alpha = img.split()[3]
bbox = alpha.getbbox()
pad = 20
if bbox:
    l, t, r, b = bbox
    l = max(0, l - pad); t = max(0, t - pad)
    r = min(img.width, r + pad); b = min(img.height, b + pad)
    img = img.crop((l, t, r, b))

# make square canvas (center) so it doesn't distort when resized to GRID x GRID
w, h = img.size
side = max(w, h)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(img, ((side - w) // 2, (side - h) // 2), img)

small = canvas.resize((GRID, GRID), Image.BOX)

# quantize RGB while preserving alpha: split channels, quantize RGB only
rgb = small.convert("RGB")
alpha_small = small.split()[3]
quant = rgb.quantize(colors=PALETTE_COLORS, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGB")
quant.putalpha(alpha_small)

quant.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_sprite_dot.png")

big = quant.resize((GRID * UPSCALE, GRID * UPSCALE), Image.NEAREST)
big.save("/Users/Yutalow420/Desktop/psl-monster/refs/egg_sprite_dot_display.png")
print("done", quant.size, big.size, "bbox:", bbox)
