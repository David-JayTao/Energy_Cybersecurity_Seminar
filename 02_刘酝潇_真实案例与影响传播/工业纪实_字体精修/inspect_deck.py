from zipfile import ZipFile
from lxml import etree as E
from collections import Counter
import sys
from pathlib import Path
for f in map(Path,sys.argv[1:]):
 with ZipFile(f) as z:
    print(f.name)
    root=E.fromstring(z.read('ppt/presentation.xml'))
    targets={x.get('Id'):x.get('Target') for x in E.fromstring(z.read('ppt/_rels/presentation.xml.rels'))}
    for item in root.findall('.//{*}embeddedFont'):
        print('EMBED',item[0].get('typeface'),[(E.QName(x).localname,targets.get(next(iter(x.attrib.values()),''))) for x in item[1:]])
    counts=Counter()
    for n in [x for x in z.namelist() if x.startswith('ppt/slides/slide') and x.endswith('.xml')]:
        x=E.fromstring(z.read(n))
        counts.update((E.QName(e).localname,e.get('typeface')) for e in x.iter() if e.get('typeface'))
        if '工业纪实终版' in f.name:
            print(n,[(t.text,t.getparent().find('{*}rPr').get('sz')) for t in x.findall('.//{*}t')])
    print('runs',counts.most_common(25))
    for n in [n for n in z.namelist() if n.startswith('ppt/fonts/')]:
        b=z.read(n);print(n,len(b),b[:12].hex())
    x=E.fromstring(z.read('ppt/theme/theme1.xml'))
    print('theme',[(E.QName(g).localname,[(E.QName(e).localname,e.get('typeface')) for e in g if E.QName(e).localname in ('latin','ea','cs')]) for g in x.findall('.//{*}fontScheme/*')])
