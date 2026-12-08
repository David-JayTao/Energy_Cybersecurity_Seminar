from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
import re
import pymupdf
from PIL import Image
p=Path(__file__).parent
deck=next(x for x in p.glob('*.pptx') if not x.name.startswith('~$'))
sheet=Image.new('RGB',(1280,1800))
notes=(p.parents[1]/'speaker_notes.md').read_text(encoding='utf-8')
with ZipFile(deck) as z, pymupdf.open(deck.with_suffix('.pdf')) as pdf:
    assert len(pdf)==10
    assert len([x for x in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',x)])==10
    for i,page in enumerate(pdf,1):
        spans=[x for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for x in l['spans']]
        assert f'P{i+10}' in page.get_text()
        for span in spans:
            assert span['bbox'][0]>=-1 and span['bbox'][2]<=page.rect.width+1, (i,span)
        note=''.join(t.text or '' for t in E.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml')).findall('.//{*}t'))
        expected=re.search(rf'## P{i+10}\s+.*?\*\*讲稿\*\*　([^\n]+)',notes,re.S).group(1)
        assert expected in note,(i,'notes mismatch')
        print(f'P{i+10}',len(expected),len(spans))
        with Image.open(p/'previews'/f'P{i+10}.png') as im:
            assert im.size==(1600,900)
            sheet.paste(im.resize((640,360),Image.Resampling.LANCZOS),((i-1)%2*640,(i-1)//2*360))
    assert all(f'ppt/fonts/noto{i}.fntdata' in z.namelist() for i in (0,1))
sheet.save(p/'全套预览.png')
