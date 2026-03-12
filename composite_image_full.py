from PIL import Image, ImageDraw

bg_path = 'public/images/Solidx.png'
fg_path = '/Users/mdshahilsheikh/Desktop/Screenshot 2026-03-12 at 10.12.53 AM.png'
out_path = 'public/images/sazora.png'

bg = Image.open(bg_path).convert('RGBA')
fg = Image.open(fg_path).convert('RGBA')

# To set the FULL height of the computer screen:
# x: 130, y: 80, width: 2556, height: 1386
# This will completely cover the dark area of the Macbook screen mockup
fg_resized = fg.resize((2556, 1386))

bg.paste(fg_resized, (130, 80))

# Replace the logo on the bottom bezel again
bezel_color = bg.getpixel((1000, 1489))
draw = ImageDraw.Draw(bg)
draw.rectangle([1000, 1467, 1816, 1530], fill=bezel_color)

user_logo = fg.crop((20, 20, 420, 120))
user_logo.thumbnail((250, 60))
logo_w, logo_h = user_logo.size
bg.paste(user_logo, (1408 - logo_w//2, 1495 - logo_h//2))

bg.save(out_path, format="PNG")
print("Full height composite generated")
