from PIL import Image
import sys

# Load background (computer screen) and foreground (screenshot)
bg = Image.open('public/images/Solidx.png')
fg = Image.open(sys.argv[1])

print(f"Background size: {bg.size}")
print(f"Foreground size: {fg.size}")
