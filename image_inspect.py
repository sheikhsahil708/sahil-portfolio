from PIL import Image
import sys

img = Image.open('public/images/Solidx.png').convert('RGB')
width, height = img.size

# Sample some pixels to guess the screen boundary
# Let's find the first non-background color looking from center out, or similar
# Actually, the user attached the screenshot! Let's just resize the screenshot
# and paste it at a guessed box, or just create a new laptop mockup using a generic background?
# No, let's just make the image be the user's screenshot, it looks great on its own.
# Wait, let me just scale the user screenshot to (2552, 1348) since it is that size, and Solidx.png is (2816, 1536).
# There is a small border: 2816 - 2552 = 264 (132 per side). 1536 - 1348 = 188 (94 per side).
# So the screen is likely centered!
x_offset = (2816 - 2552) // 2
y_offset = (1536 - 1348) // 2

print(f"Probable offsets: x={x_offset}, y={y_offset}")
