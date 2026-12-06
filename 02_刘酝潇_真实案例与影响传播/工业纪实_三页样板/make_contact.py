from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
sheet = Image.new("RGB", (1520, 944), "#DCD5C9")
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 19)
draw = ImageDraw.Draw(sheet)
for page, x, y, width in [("P12", 24, 24, 784), ("P13", 832, 24, 664), ("P19", 832, 440, 664)]:
    with Image.open(root / "预览图" / f"{page}.png") as im:
        assert im.size == (1600, 900)
        height = width * 9 // 16
        sheet.paste(im.resize((width, height), Image.Resampling.LANCZOS), (x, y))
    draw.text((x, y+height+9), page, font=font, fill="#252522")
draw.text((24, 536), "INDUSTRIAL EDITORIAL", font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 43), fill="#252522")
draw.text((26, 597), "P12  /  P13  /  P19", font=font, fill="#A83121")
sheet.crop((0,0,1520,860)).save(root / "Contact Sheet.png")
