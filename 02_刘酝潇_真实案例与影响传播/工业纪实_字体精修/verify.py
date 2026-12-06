from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from PIL import Image
import pymupdf
import sys,re

p=Path(__file__).parent
dest=next(p.glob('*.pptx'))
with ZipFile(sys.argv[1]) as orig, ZipFile(dest) as z:
    changed=[n for n in orig.namelist() if orig.read(n)!=z.read(n)]
    assert all(re.fullmatch(r'ppt/slides/slide\d+\.xml',n) or n in ('ppt/presentation.xml','ppt/_rels/presentation.xml.rels','[Content_Types].xml') for n in changed)
    print('Notes, graphics media and other package parts unchanged.')
    rel={e.get('Id'):e.get('Target') for e in E.fromstring(z.read('ppt/_rels/presentation.xml.rels'))}
    for node in E.fromstring(z.read('ppt/presentation.xml')).findall('.//{*}embeddedFont'):
        print(node[0].get('typeface'),[(E.QName(s).localname,len(z.read('ppt/'+rel[next(iter(s.attrib.values()))]))) for s in node[1:]])
sheet=Image.new('RGB',(1280,1800),'#F5F0E7')
with pymupdf.open(dest.with_suffix('.pdf')) as pdf:
    assert len(pdf)==10
    for i,page in enumerate(pdf):
        spans=[s for b in page.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
        print(i+11,[(s['font'],s['text']) for s in spans if s['size']>=24][:7])
        assert f'P{i+11}' in page.get_text()
        with Image.open(p/'previews'/f'P{i+11}.png') as png:
            sheet.paste(png.resize((640,360),Image.Resampling.LANCZOS),(i%2*640,i//2*360))
sheet.save(p/'Contact Sheet.png')
