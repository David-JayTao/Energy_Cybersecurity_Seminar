from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw, ImageFont
import pymupdf

p = Path(__file__).resolve().parent
deck = next(p.glob('*.pptx'))
pdf = deck.with_suffix('.pdf')
ns = {'a':'http://schemas.openxmlformats.org/drawingml/2006/main', 'p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
sheet = Image.new('RGB',(1312,1986),'#DCD5C9')
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',19)
with ZipFile(deck) as archive, pymupdf.open(pdf) as document:
    assert len(document)==10
    for i in range(1,11):
        page=f'P{i+10}'
        slide=ET.fromstring(archive.read(f'ppt/slides/slide{i}.xml'))
        note=ET.fromstring(archive.read(f'ppt/notesSlides/notesSlide{i}.xml'))
        slide_text=[n.text for n in slide.findall('.//a:t',ns)]
        assert len(slide_text)>=6 and page in slide_text
        assert (p/'notes'/f'{page}.md').read_text(encoding='utf-8').strip() in ''.join(n.text or '' for n in note.findall('.//a:t',ns))
        assert page in document[i-1].get_text()
        assert abs(document[i-1].rect.width/document[i-1].rect.height-16/9)<.001
        x,y=10+(i-1)%2*652,10+(i-1)//2*395
        with Image.open(p/'previews'/f'{page}.png') as im:
            assert im.size==(1600,900)
            sheet.paste(im.convert('RGB').resize((640,360),Image.Resampling.LANCZOS),(x,y))
        draw.text((x+2,y+364),page,font=font,fill='#252522')
sheet.save(p/'Contact Sheet.png')
print('Verified 10 editable slides, matching notes, PDF pages and PNGs.')
