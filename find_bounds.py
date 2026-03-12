from PIL import Image

bg_path = 'public/images/Solidx.png'
bg = Image.open(bg_path).convert('RGB')
w, h = bg.size

# We are looking for the large dark rectangle representing the screen.
# The screen is likely bounded by the silver/gray bezel.
# Let's find the bounds of pixels that are very dark (e.g., RGB < (50, 50, 50))
# However, the screen in Solidx.png currently contains the old "Solid Starter" screenshot!
# So it's NOT black! It contains an actual webpage screenshot.
# But we can find the bounds of that website by looking for the bezel.
# The bezel is likely gray. Let's sample a pixel from the bezel, e.g., at (100, h//2)
bezel_color_left = bg.getpixel((50, h//2))
bezel_color_top = bg.getpixel((w//2, 50))
bezel_color_bottom = bg.getpixel((w//2, h - 50))

print(f"Bezel colors: Left={bezel_color_left}, Top={bezel_color_top}, Bottom={bezel_color_bottom}")

# Let's scan from the middle of the screen outwards to find the bezel edge.
# Start at (w//2, h//2)
start_x = w // 2
start_y = h // 2

# Find top bound
top = start_y
while top > 0:
    r,g,b = bg.getpixel((start_x, top))
    # If it becomes bezel colored (gray/dark gray), we stop.
    # The bezel of a macbook is usually distinct from the screen content.
    # What if we just use the first script's findings? The first script matched the size of the uploaded image.
    # The uploaded image is exactly 2552 x 1348.
    top -= 1

# Actually, a simpler way is just to ask the user if the new dimensions look good.
