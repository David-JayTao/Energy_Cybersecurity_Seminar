import sys
from zipfile import ZipFile
from lxml import etree as E
with ZipFile(sys.argv[1]) as z:
 for i in (1,2,3,4,5,6,7,8,9,10):
    print(i)
    x=E.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
    for sp in x.findall('.//{*}sp'):
        t=sp.find('.//{*}t')
        if t is None: continue
        q=sp.find('./{*}spPr/{*}xfrm')
        r=t.getparent().find('{*}rPr')
        print(t.text, [round(int(v)/9525) for k in q for v in k.attrib.values()],r.get('b'))
