"""Create a presenter reading edition from editable slides and the existing script."""
from io import BytesIO
from pathlib import Path
import re
from struct import pack
import sys
from zipfile import ZipFile, ZIP_DEFLATED

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from lxml import etree as E
from PIL import ImageFont

source, output, variable, notes = map(Path, sys.argv[1:])
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
q = lambda ns, name: f'{{{ns}}}{name}'
scale = 9525


def text_box(tree, shape_id, x, y, width, height, lines, size, color, line_px):
    shape = E.SubElement(tree, q(P, 'sp'))
    nv = E.SubElement(shape, q(P, 'nvSpPr'))
    E.SubElement(nv, q(P, 'cNvPr'), id=str(shape_id), name='页面讲稿')
    E.SubElement(nv, q(P, 'cNvSpPr'), txBox='1')
    E.SubElement(nv, q(P, 'nvPr'))
    xf = E.SubElement(E.SubElement(shape, q(P, 'spPr')), q(A, 'xfrm'))
    E.SubElement(xf, q(A, 'off'), x=str(x*scale), y=str(y*scale))
    E.SubElement(xf, q(A, 'ext'), cx=str(width*scale), cy=str(height*scale))
    body = E.SubElement(shape, q(P, 'txBody'))
    E.SubElement(body, q(A, 'bodyPr'), wrap='none', lIns='0', rIns='0', tIns='0', bIns='0')
    E.SubElement(body, q(A, 'lstStyle'))
    for line in lines:
        para = E.SubElement(body, q(A, 'p'))
        spacing = E.SubElement(E.SubElement(para, q(A, 'pPr')), q(A, 'lnSpc'))
        E.SubElement(spacing, q(A, 'spcPts'), val=str(round(line_px*75)))
        run = E.SubElement(para, q(A, 'r'))
        props = E.SubElement(run, q(A, 'rPr'), sz=str(round(size*75)), lang='zh-CN')
        E.SubElement(E.SubElement(props, q(A, 'solidFill')), q(A, 'srgbClr'), val=color)
        for tag in ('latin', 'ea', 'cs'):
            E.SubElement(props, q(A, tag), typeface='Noto Sans SC')
        E.SubElement(run, q(A, 't')).text = line


def wrap(text, font, width):
    lines, line = [], ''
    for token in re.findall(r'[A-Za-z0-9]+(?:[.·-][A-Za-z0-9]+)*|.', text):
        if line and font.getlength(line+token) > width and token not in '，。、：；？！）':
            if line[-1] in '（“':
                token, line = line[-1]+token, line[:-1]
            lines.append(line)
            line = token
        else:
            line += token
    return lines+[line]


def embed(font, chars):
    assert font['OS/2'].fsType == 0
    missing = chars - font.getBestCmap().keys()
    assert not missing, missing
    options = subset.Options()
    options.name_IDs = ['*']
    subsetting = subset.Subsetter(options=options)
    subsetting.populate(unicodes=chars)
    subsetting.subset(font)
    stream = BytesIO()
    font.save(stream)
    data = stream.getvalue()
    font = TTFont(BytesIO(data))
    os = font['OS/2']
    header = pack('<4I', 0, len(data), 0x20001, 0) + bytes(vars(os.panose).values())
    header += pack('<BBIHH', 1, 0, os.usWeightClass, 0, 0x504C)
    header += pack('<11I', os.ulUnicodeRange1, os.ulUnicodeRange2, os.ulUnicodeRange3,
                   os.ulUnicodeRange4, os.ulCodePageRange1, os.ulCodePageRange2,
                   font['head'].checkSumAdjustment, 0, 0, 0, 0)
    for index in (1, 2, 5, 4):
        name = font['name'].getDebugName(index).encode('utf-16le')
        header += pack('<HH', 0, len(name)) + name
    header += pack('<HH', 0, 0)
    return pack('<I', len(header)+len(data))+header[4:]+data


titles = [
    '能源运行为什么会中断？', '乌克兰区域配电中断', '典型配电控制系统',
    '能登录，怎样变成能操作？', '分闸后，下游何时失电？',
    '供电恢复与远控恢复', '影响会扩到哪里，又会持续多久？',
    '为什么决定停运管道？', '谁改变了运行状态？', '把两个问题交给下一部分'
]
anchors = [
    '先讲设备动作，再讲运营决定。', '22.5 万是配电客户数。', '沿红线讲指令，沿蓝线讲反馈。',
    '访问条件与实际操作分别找证据。', '看分闸点，再看有没有备用电源。',
    '送电完成和远控恢复分别验收。', '按权限、供电、恢复三个条件讲。',
    '先讲停运决定，再讲恢复时间。', '同一行比较两案的证据。',
    '把操作核验和恢复决策留给下节。',
]
patches, narration = {}, []
used = set()
with ZipFile(source) as old:
    font_info = old.read('ppt/fonts/noto0.fntdata')
    font_size = int.from_bytes(font_info[4:8], 'little')
    used.update(TTFont(BytesIO(font_info[-font_size:])).getBestCmap())
    for page, title in enumerate(titles, 11):
        part = f'ppt/slides/slide{page-10}.xml'
        slide = E.fromstring(old.read(part))
        tree = slide.find('.//'+q(P, 'spTree'))
        speech = (notes/f'P{page}.md').read_text(encoding='utf-8').strip()
        speech = speech.replace('这两行案例','左侧的两个案例')
        speech = speech.replace('图下方列出了转供的条件。','下面看转供条件。')
        speech = speech.replace('表里最后一行比较恢复：','最后比较恢复：')
        speech = speech.replace('页面上方的虚线','左图上方的虚线')
        narration.append(speech)
        size = 23
        font = ImageFont.truetype(str(variable), size)
        sentence = re.split(r'(?<=[。！？])', speech)
        paragraphs, current = [], ''
        for s in sentence:
            current += s
            if len(current) >= 88:
                paragraphs.append(current)
                current = ''
        if current: paragraphs.append(current)
        lines = [wrap(s, font, 728) for s in paragraphs]
        leading = 30
        assert sum(map(len,lines))*leading+(len(lines)-1)*9 <= 580, (page,lines)
        shape_id = max(int(x.get('id')) for x in tree.iter(q(P,'cNvPr')))+1
        # The verified original preview is the visual reference. The narration stays editable.
        for child in list(tree)[2:]: tree.remove(child)
        pic = E.SubElement(tree,q(P,'pic'))
        nv = E.SubElement(pic,q(P,'nvPicPr'))
        E.SubElement(nv,q(P,'cNvPr'),id=str(shape_id),name='原页图示')
        E.SubElement(nv,q(P,'cNvPicPr'))
        E.SubElement(nv,q(P,'nvPr'))
        fill = E.SubElement(pic,q(P,'blipFill'))
        E.SubElement(fill,q(A,'blip'),{q(R,'embed'):'rIdReadingPreview'})
        E.SubElement(E.SubElement(fill,q(A,'stretch')),q(A,'fillRect'))
        props=E.SubElement(pic,q(P,'spPr'))
        xf=E.SubElement(props,q(A,'xfrm'))
        E.SubElement(xf,q(A,'off'),x=str(48*scale),y=str(196*scale))
        E.SubElement(xf,q(A,'ext'),cx=str(440*scale),cy=str(round(247.5*scale)))
        E.SubElement(E.SubElement(props,q(A,'prstGeom'),prst='rect'),q(A,'avLst'))
        relpart=f'ppt/slides/_rels/slide{page-10}.xml.rels'
        rels=E.fromstring(old.read(relpart))
        filename=f'reading-P{page}.png'
        E.SubElement(rels,q(E.QName(rels).namespace,'Relationship'),Id='rIdReadingPreview',
                     Type=R+'/image',Target='../media/'+filename)
        patches[relpart]=E.tostring(rels)
        patches['ppt/media/'+filename]=(source.parent/'previews'/f'P{page}.png').read_bytes()
        bg = slide.find('.//'+q(P,'bg'))
        if bg is not None: bg.getparent().remove(bg)
        cmn=slide.find(q(P,'cSld'))
        bg=E.Element(q(P,'bg'))
        cmn.insert(0,bg)
        bgp=E.SubElement(bg,q(P,'bgPr'))
        E.SubElement(E.SubElement(bgp,q(A,'solidFill')),q(A,'srgbClr'),val='F5F0E7')
        E.SubElement(bgp,q(A,'effectLst'))
        shape_id+=1
        labels=[f'第 {page-10:02d} 段  /  P{page}', title, anchors[page-11]]
        lh=[19,33,17]
        for k,(label,sz,y) in enumerate(zip(labels,lh,(62,100,456))):
            if k==1:
                cut=wrap(label,ImageFont.truetype(str(variable),sz),440)
            else:
                cut=[label]
            text_box(tree,shape_id,48,y,440,85,cut,sz,'A83121' if k==0 else '252522',sz+5)
            shape_id+=1
            used.update(map(ord,label))
        y=54
        for paragraph in lines:
            text_box(tree,shape_id,527,y,733,len(paragraph)*leading+6,paragraph,size,'252522',leading)
            y+=len(paragraph)*leading+9
            shape_id+=1
        used.update(map(ord,speech))
        patches[part]=E.tostring(slide)
        print(page,len(speech),sum(map(len,lines)),y)
    font=instantiateVariableFont(TTFont(variable),{'wght':400},updateFontNames=True)
    types=E.fromstring(old.read('[Content_Types].xml'))
    if not any(e.get('Extension')=='png' for e in types):
        E.SubElement(types,q(E.QName(types).namespace,'Default'),Extension='png',ContentType='image/png')
    patches['[Content_Types].xml']=E.tostring(types)
    patches['ppt/fonts/noto0.fntdata']=embed(font,used)
    with ZipFile(output,'w',ZIP_DEFLATED) as out:
        for part in old.namelist():
            out.writestr(part,patches.pop(part) if part in patches else old.read(part))
        for part,data in patches.items(): out.writestr(part,data)
print('Total speech characters:',sum(map(len,narration)))
