from PIL import Image, ImageDraw, ImageFont
import sys

# Paths
bg_path = 'public/images/Solidx.png'
fg_path = '/Users/mdshahilsheikh/Desktop/Screenshot 2026-03-12 at 10.12.53 AM.png'
out_path = 'public/images/sazora.png'

bg = Image.open(bg_path).convert('RGBA')
fg = Image.open(fg_path).convert('RGBA')

# 1. Overlay the screenshot onto the laptop screen area.
# The screen is likely from (132, 94) to (132+2552, 94+1348)
bg.paste(fg, (132, 94))

# 2. Replace the old logo on the bottom bezel.
# Sample the background color of the bezel at x=1000, y=1489 (left of center to avoid logo)
bezel_color = bg.getpixel((1000, 1489))

# Draw a rectangle to cover the center of the bottom bezel to hide the old logo
draw = ImageDraw.Draw(bg)
# Cover an area from x=1000 to x=1816, y=1445 to y=1520 to be safe
draw.rectangle([1000, 1445, 1816, 1530], fill=bezel_color)

# Extract the user's logo from the top-left of the screenshot or simply write text.
# The user logo is likely at the top left of the screenshot: e.g. x=50, y=50 to x=350, y=150
# Let's crop a box from the screenshot and put it on the bezel, scaled down if needed.
# But simply pasting might not look clean on the bezel. The logo "Shazora." might have a white background.
# Since the bezel is likely dark/silver, pasting a white rectangle looks bad.
# Let's crop the actual logo from the screenshot (which has a header).
# Let's assume the screenshot header is white, and the logo is on the left.
# Wait, let's just use text "Shazora." since it's cleaner, or simply leave the bezel blank. 
# "replace solid started logo with my website logo" - I can crop the logo from the screenshot and remove the background or just put the raw crop if the user bezel is close to white?
# Let's crop the logo from foreground: (x0=0, y0=0, x1=350, y1=100)
# But wait, it's safer to just paste the screenshot's top-left corner (the logo) as is onto the bezel.
# Let's crop a small box containing the logo: top-left of user screenshot: (30, 30, 400, 100) -> rough guess
# First, let's just make the bezel blank (it removes the Solid Starter logo), then paste the logo.
user_logo = fg.crop((20, 20, 420, 120))
user_logo.thumbnail((250, 60))
logo_w, logo_h = user_logo.size
# Paste the user logo on the bottom bezel, centered.
bg.paste(user_logo, (1408 - logo_w//2, 1489 - logo_h//2))

bg.save(out_path, format="PNG")
print(f"Composited and saved to {out_path}")
