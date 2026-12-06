"""Synchronize credits, source records and speaker notes with the authored pages."""
from pathlib import Path
import json, re, math
from xml.etree import ElementTree as ET

p = Path(__file__).resolve().parent
out = p.parent
def replace(path, pairs):
    value = path.read_text(encoding='utf-8')
    for old, new in pairs:
        value = value.replace(old, new)
    path.write_text(value, encoding='utf-8')

replace(p/'design_spec.md', [('web | Pending','web | Sourced'),('左侧大幅工程设施照片，右侧数字与日期','左侧数字与日期，右侧工程设施照片')])
replace(p/'svg_output/02_P12.svg',[('56 182 500 405','56 182 500 428'),('配电设施场景示意　·　照片与事件地点无关','美国变电设施示意　·　David Ratledge / CC BY 4.0')])
replace(p/'svg_output/08_P18.svg',[('输油管线场景示意　·　非事件现场','输油设施示意　·　John Vachon / NARA')])
replace(p/'svg_output/10_P20.svg',[('56 390 1168 178','56 390 1168 158')])
source = (p/'sources/完整演讲逐字稿.md').read_text(encoding='utf-8')
sections = re.split(r'^## P\d+｜[^\n]+\n',source,flags=re.M)[1:]
notes, delivery, timing = [], [], []
for i,(section,slide) in enumerate(zip(sections,sorted((p/'svg_output').glob('*.svg'))),11):
    speech = re.sub(r'^预计\d+秒。','',section.strip()).strip()
    for old,new in [('图里的箭头','图里的连线'),('底下较粗的绿色线才是电力经过的线路','底下较粗的青绿色线表示一次供电线路'),('我们故意把备用供电画在旁边，而没有自动接上，因为是否能够转供','图下方列出了转供的条件。能否恢复送电'),('图下方把恢复分成两条进程','图中把恢复分成两条进程'),('这几类作用画在不同位置，因为','这些损害的对象和后果不同。'),('BlackEnergy可以在备答时解释为帮助入侵的工具，但它的名称不能替代这里的机制。','')]:
        speech=speech.replace(old,new)
    title=ET.parse(slide).findall('.//{*}g')[0].findall('{*}text')[1].text
    units=len(re.findall(r'[\u3400-\u9fff]|[A-Za-z0-9]+',speech))
    seconds=round(units/270*60+5)
    timing.append([i,units,seconds])
    notes.append(f'# {slide.stem}\n\n{speech}')
    delivery.append(f'## P{i}　{title}\n\n预计 {seconds} 秒，含指图停顿。\n\n{speech}')
(p/'notes/total.md').write_text('\n\n---\n\n'.join(notes)+'\n',encoding='utf-8')
(out/'P11-P20_逐页演讲备注.md').write_text('# 第二部分逐页演讲备注\n\n'+'\n\n'.join(delivery),encoding='utf-8')
(p/'validation/timing.json').write_text(json.dumps(timing),encoding='utf-8')
photos=json.loads((p/'images/image_sources.json').read_text(encoding='utf-8'))['items']
records=['# 图片与资料来源','两幅照片均为真实设施的场景示意。放映时按图框居中裁切。其余示意图由小组按注明的资料绘制。']
for page,photo in zip([12,18],sorted(photos,key=lambda q:q['filename'],reverse=True)):
    records.append(f"## P{page}　{photo['title']}\n\n摄影者 {photo['author']}。原图 {photo['width']} × {photo['height']}。许可 {photo['license_name']}。 [原始条目]({photo['source_page_url']})"+(f"　[许可说明]({photo['license_url']})" if photo['license_url'] else ''))
refs=(p/'sources/本部分参考文献.md').read_text(encoding='utf-8').replace('(../sources/','(../../sources/')
records.append(refs)
(out/'图片与资料来源.md').write_text('\n\n'.join(records),encoding='utf-8')
print('Speech timing:',timing,'seconds:',sum(x[2] for x in timing))
