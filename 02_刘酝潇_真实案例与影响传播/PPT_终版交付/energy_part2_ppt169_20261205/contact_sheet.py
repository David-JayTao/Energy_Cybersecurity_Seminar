from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont
directory, output = map(Path, sys.argv[1:])
sheet = Image.new('RGB', (1312, 5*395+14), '#E4E9ED')
font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 19)
for index, page in enumerate(sorted(directory.glob('P*.png'))):
    x, y = 10+(index%2)*652, 10+(index//2)*395
    with Image.open(page) as bitmap:
        sheet.paste(bitmap.convert('RGB').resize((640,360),Image.Resampling.LANCZOS),(x,y))
    ImageDraw.Draw(sheet).text((x+2,y+364),page.stem,font=font,fill='#142B46')
sheet.save(output)
