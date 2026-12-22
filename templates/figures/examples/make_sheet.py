"""Put all example plots on one overview sheet, all at the same scale.

    python make_sheet.py [output.png]      (needs Pillow)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).parent
files = [here / 'out' / (s.stem[3:] + '.png')
         for s in sorted(here.glob('[0-9][0-9]_*.py'))]
scale, width, pad, top, caption = 130 / 300, 4000, 40, 120, 56   # PNGs have 300 dpi

images = []
for f in files:
    im = Image.open(f).convert('RGB')
    images.append(im.resize((round(im.width * scale), round(im.height * scale)),
                            Image.LANCZOS))
rows, row, used = [], [], pad
for f, im in zip(files, images):
    if row and used + im.width + pad > width:
        rows.append(row)
        row, used = [], pad
    row.append((f, im))
    used += im.width + pad
rows.append(row)

height = top + sum(max(im.height for _, im in r) + caption + pad for r in rows)
sheet = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(sheet)
fonts = '/System/Library/Fonts/Supplemental/'
bold = ImageFont.truetype(fonts + 'Arial Bold.ttf', 44)
plain = ImageFont.truetype(fonts + 'Arial.ttf', 32)
draw.text((pad, 30), 'RingeLab example plots', fill=(57, 57, 57), font=bold)
draw.text((pad + 560, 40), 'all data are synthetic (made up for the guide)',
          fill=(94, 94, 94), font=plain)
y = top
for r in rows:
    tall = max(im.height for _, im in r)
    x = pad
    for f, im in r:
        name = f.stem.replace('_', ' ')
        draw.text((x, y), name, fill=(63, 130, 117), font=plain)
        sheet.paste(im, (x, y + caption + (tall - im.height) // 2))
        x += im.width + pad
    y += tall + caption + pad
out = Path(sys.argv[1]) if len(sys.argv) > 1 else here / 'out' / 'overview.png'
sheet.save(out)
print(out, sheet.size)
