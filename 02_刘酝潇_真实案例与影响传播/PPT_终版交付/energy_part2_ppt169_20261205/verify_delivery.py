from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import re, json, hashlib
import pymupdf
from PIL import Image
p=Path(__file__).resolve().parent
out=p.parent
repo=p.parents[2]
baseline=json.loads((p/'validation/baseline_hashes.json').read_text(encoding='utf-8'))
changed=[name for name,digest in baseline.items() if hashlib.sha256((repo/name).read_bytes()).hexdigest()!=digest]
assert not changed, changed
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
with ZipFile(next(out.glob('*终版.pptx'))) as z, pymupdf.open(next(out.glob('*预览.pdf'))) as pdf:
    assert len(pdf)==10
    assert len([s for s in z.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',s)])==10
    counts=[]
    for i in range(1,11):
        x=E.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
        n=E.fromstring(z.read(f'ppt/notesSlides/notesSlide{i}.xml'))
        note=''.join(n.xpath('//a:t/text()',namespaces=ns))
        expected=(p/'notes'/f'{i:02}_P{i+10}.md').read_text(encoding='utf-8').strip()
        assert expected in note
        texts=x.xpath('//a:t/text()',namespaces=ns)
        assert f'P{i+10}' in texts
        assert f'P{i+10}' in pdf[i-1].get_text()
        assert abs(pdf[i-1].rect.width/pdf[i-1].rect.height-16/9)<0.001
        with Image.open(out/'预览图'/f'P{i+10}.png') as image:
            assert image.size==(1600,900)
        counts.append([i+10,len(texts),len(x.xpath('//p:pic',namespaces=ns)),len(x.xpath('//a:tbl',namespaces=ns))])
    assert counts[8][3]==1 and sum(c[2] for c in counts)==2
    print('page,text runs,photos,tables',counts)
    print('Verified notes, 10 slides/PDF/PNG. Original file hashes unchanged:',len(baseline))
    (p/'validation/final_verification.json').write_text(json.dumps(dict(counts=counts,original_hashes=len(baseline),slides=10,pdf_pages=10,notes=10),indent=2),encoding='utf-8')
