from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from struct import unpack_from
from collections import Counter
from xml.etree import ElementTree as E
from PIL import Image
from fontTools.ttLib import TTFont
import pymupdf,sys

root=Path(__file__).parent
deck=root/'第二部分_P11-P20_课堂终稿.pptx'
sheet=Image.new('RGB',(1280,1800))
with ZipFile(deck) as z, ZipFile(sys.argv[1]) as old, pymupdf.open(deck.with_suffix('.pdf')) as pdf:
    assert len(pdf)==10
    assert all(z.read(n)==old.read(n) for n in old.namelist() if n.startswith(('ppt/notesSlides/','ppt/media/')))
    embeds=[n for n in z.namelist() if n.startswith('ppt/fonts/')]
    assert len(embeds)==4
    cmaps={}
    for i in (0,1):
        payload=z.read(f'ppt/fonts/noto{i}.fntdata')
        size=unpack_from('<I',payload,4)[0]
        cmaps[i]=TTFont(BytesIO(payload[-size:])).getBestCmap()
    actual=Counter()
    for i,page in enumerate(pdf,1):
        xml=E.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
        for run in xml.findall('.//{*}r'):
            rp=run.find('{*}rPr')
            t=run.find('{*}t').text
            face=rp.find('{*}ea').get('typeface')
            assert face in ('Noto Sans SC','猫啃网风雅宋','思源宋体 CN Heavy')
            if face=='Noto Sans SC': assert set(map(ord,t)) <= cmaps[int(rp.get('b')=='1')].keys()
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    actual[s['font']]+=1
                    assert s['bbox'][0]>=-1 and s['bbox'][2]<=page.rect.width+1,s
        assert f'P{i+10}' in page.get_text()
        with Image.open(root/'previews'/f'P{i+10}.png') as im:
            assert im.size==(1600,900)
            sheet.paste(im.resize((640,360),Image.Resampling.LANCZOS),((i-1)%2*640,(i-1)//2*360))
sheet.save(root/'全套预览.png')
print('PDF actual fonts:',actual)
print('10 slides; 4 embedded resources; notes and media byte-identical.')
