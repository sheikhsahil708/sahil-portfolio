from PIL import Image

bg_path = 'public/images/Solidx.png'
bg = Image.open(bg_path).convert('RGB')
w, h = bg.size

# Assuming the bezel is a very dark gray/black border around the screen
# The old screenshot "Solid Starter" is inside. 
# Let's sample the pixels along the center horizontal and vertical lines.
cx, cy = w // 2, h // 2

# Find Top
top = cy
while top > 0:
    r,g,b = bg.getpixel((cx, top))
    # Bezel is black/dark gray (e.g., RGB < (30,30,30))
    if r < 30 and g < 30 and b < 30:
        break
    top -= 1

# Find Bottom
bottom = cy
while bottom < h - 1:
    r,g,b = bg.getpixel((cx, bottom))
    if r < 30 and g < 30 and b < 30:
        break
    bottom += 1

# Find Left
left = cx
while left > 0:
    r,g,b = bg.getpixel((left, cy))
    if r < 30 and g < 30 and b < 30:
        break
    left -= 1

# Find Right
right = cx
while right < w - 1:
    r,g,b = bg.getpixel((right, cy))
    if r < 30 and g < 30 and b < 30:
        break
    right += 1

print(f"Detected screen bounds: {left}, {top}, {right}, {bottom}")
print(f"Calculated width={right-left}, height={bottom-top}")
