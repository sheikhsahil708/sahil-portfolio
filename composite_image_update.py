from PIL import Image, ImageDraw

bg_path = 'public/images/Solidx.png'
fg_path = '/Users/mdshahilsheikh/Desktop/Screenshot 2026-03-12 at 10.12.53 AM.png'
out_path = 'public/images/sazora.png'

bg = Image.open(bg_path).convert('RGBA')
fg = Image.open(fg_path).convert('RGBA')

# Adjust top height slightly: Shift the top border down by 20 pixels 
# The screen area bottom remains the same (1442).
bg.paste(fg.resize((2552, 1348 - 20)), (132, 114))

# Replace the logo on the bottom bezel again
bezel_color = bg.getpixel((1000, 1489))
draw = ImageDraw.Draw(bg)
draw.rectangle([1000, 1445, 1816, 1530], fill=bezel_color)

user_logo = fg.crop((20, 20, 420, 120))
user_logo.thumbnail((250, 60))
logo_w, logo_h = user_logo.size
bg.paste(user_logo, (1408 - logo_w//2, 1489 - logo_h//2))

bg.save(out_path, format="PNG")
print("Done")
