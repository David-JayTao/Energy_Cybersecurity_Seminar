from collections import defaultdict
from copy import deepcopy
from io import BytesIO
from pathlib import Path
from struct import pack
from zipfile import ZipFile, ZIP_DEFLATED
import sys
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from lxml import etree as E

source, destination = map(Path,sys.argv[1:3])
A='http://schemas.openxmlformats.org/drawingml/2006/main'
P='http://schemas.openxmlformats.org/presentationml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
q=lambda ns,tag:f'{{{ns}}}{tag}'
face='Noto Sans SC'
usage=defaultdict(set)
fonts={b:instantiateVariableFont(TTFont(sys.argv[3]),{'wght':700 if b else 400},updateFontNames=True) for b in (False,True)}
additions={
11:[(56,618,1160,15,'比较两案时，先定位改变运行状态的动作，再看服务损失和恢复条件。')],
12:[(462,644,760,14,'客户数按配电服务统计，停电时长随区域而异。')],
13:[(325,636,890,14,'SCADA 组织监控与数据采集，HMI 是操作员界面，RTU 连接通信与执行回路。')],
14:[(86,580,1100,15,'核对控制记录、开关位置与实际停电范围，才能判断设备动作造成的影响。')],
15:[(83,624,1120,15,'例如备用馈线容量不足时，只能在安全约束内恢复部分负荷。')],
16:[(76,637,1120,14,'上轨看负荷是否重新得电，下轨还要确认监视数据和控制回路可信。')],
17:[(530,209,685,13,'例：只读账号与跨站操作账号对应不同风险。'),(530,364,685,13,'联络线和剩余容量会改变同一次分闸的后果。'),(530,519,685,13,'远控不可用时，调度和到场时间会延长现场恢复。')],
18:[(572,487,650,13,'停运决定可用公司的国会听证陈述交叉核对。')],
19:[(55,622,680,14,'证据重点：操作记录、开关位置与客户失电。'),(812,622,414,14,'证据重点：停运指令与安全重启依据。')],
20:[(242,297,980,16,'验证操作时，比对请求、授权记录和实际设备反馈。'),(242,506,980,16,'恢复演练应明确降级、停运和安全重启的判断条件。')]
}

def change(rp, text):
    bold=rp.get('b')=='1'
    usage[bold].update(map(ord,text))
    assert set(map(ord,text)) <= fonts[bold].getBestCmap().keys(),text
    for tag in ('latin','ea','cs','sym'):
        el=rp.find(q(A,tag))
        if el is None: el=E.SubElement(rp,q(A,tag))
        el.set('typeface',face)

def annotate(tree, ident, item, page):
    x,y,w,pt,text=item
    ink='E8DCCD' if page in (11,14,20) or (page==19 and x>800) else '665C52'
    sp=E.SubElement(tree,q(P,'sp'))
    nv=E.SubElement(sp,q(P,'nvSpPr'))
    E.SubElement(nv,q(P,'cNvPr'),id=str(ident),name='课堂补充')
    E.SubElement(nv,q(P,'cNvSpPr'),txBox='1')
    E.SubElement(nv,q(P,'nvPr'))
    xf=E.SubElement(E.SubElement(sp,q(P,'spPr')),q(A,'xfrm'))
    E.SubElement(xf,q(A,'off'),x=str(x*9525),y=str(y*9525))
    E.SubElement(xf,q(A,'ext'),cx=str(w*9525),cy=str(2*pt*9525))
    tx=E.SubElement(sp,q(P,'txBody'))
    E.SubElement(tx,q(A,'bodyPr'),wrap='none',lIns='0',rIns='0',tIns='0',bIns='0')
    E.SubElement(tx,q(A,'lstStyle'))
    r=E.SubElement(E.SubElement(tx,q(A,'p')),q(A,'r'))
    rp=E.SubElement(r,q(A,'rPr'),sz=str(pt*100),lang='zh-CN')
    E.SubElement(E.SubElement(rp,q(A,'solidFill')),q(A,'srgbClr'),val=ink)
    change(rp,text)
    E.SubElement(r,q(A,'t')).text=text

def embed(font, chars):
    assert font['OS/2'].fsType==0
    opts=subset.Options()
    opts.name_IDs=['*']
    sub=subset.Subsetter(options=opts)
    sub.populate(unicodes=chars)
    sub.subset(font)
    buf=BytesIO()
    font.save(buf)
    sfnt=buf.getvalue()
    font=TTFont(BytesIO(sfnt))
    os=font['OS/2']
    header=pack('<4I',0,len(sfnt),0x20001,0)+bytes(vars(os.panose).values())
    header+=pack('<BBIHH',1,0,os.usWeightClass,0,0x504C)
    header+=pack('<11I',os.ulUnicodeRange1,os.ulUnicodeRange2,os.ulUnicodeRange3,os.ulUnicodeRange4,os.ulCodePageRange1,os.ulCodePageRange2,font['head'].checkSumAdjustment,0,0,0,0)
    for n in (1,2,5,4):
        name=font['name'].getDebugName(n).encode('utf-16le')
        header+=pack('<HH',0,len(name))+name
    header+=pack('<HH',0,0)
    return pack('<I',len(header)+len(sfnt))+header[4:]+sfnt

with ZipFile(source) as src:
    updates={}
    for page in range(11,21):
        part=f'ppt/slides/slide{page-10}.xml'
        root=E.fromstring(src.read(part))
        tree=root.find('.//'+q(P,'spTree'))
        for r in root.findall('.//'+q(A,'r')):
            rp=r.find(q(A,'rPr'))
            if rp.find(q(A,'ea')).get('typeface') not in ('猫啃网风雅宋','思源宋体 CN Heavy'):
                change(rp,r.findtext(q(A,'t')))
        largest=max(int(x.get('id')) for x in tree.iter(q(P,'cNvPr')))
        for i,item in enumerate(additions[page],largest+1): annotate(tree,i,item,page)
        updates[part]=E.tostring(root)
    pres=E.fromstring(src.read('ppt/presentation.xml'))
    lst=pres.find(q(P,'embeddedFontLst'))
    relpath='ppt/_rels/presentation.xml.rels'
    rel=E.fromstring(src.read(relpath))
    removed=set()
    for item in list(lst):
        if item[0].get('typeface') not in ('等线','微软雅黑'): continue
        for style in item[1:]:
            link=next(x for x in rel if x.get('Id')==style.get(q(R,'id')))
            removed.add('ppt/'+link.get('Target'))
            rel.remove(link)
        lst.remove(item)
    entry=E.SubElement(lst,q(P,'embeddedFont'))
    E.SubElement(entry,q(P,'font'),typeface=face)
    for bold in (False,True):
        rid=f'rIdOpenFont{int(bold)}'
        target=f'fonts/noto{int(bold)}.fntdata'
        E.SubElement(entry,q(P,'bold' if bold else 'regular'),{q(R,'id'):rid})
        E.SubElement(rel,q(E.QName(rel).namespace,'Relationship'),Id=rid,Type=R+'/font',Target=target)
        updates['ppt/'+target]=embed(fonts[bold],usage[bold])
    updates['ppt/presentation.xml']=E.tostring(pres)
    updates[relpath]=E.tostring(rel)
    for part in src.namelist():
        if part.startswith('ppt/theme/theme') and part.endswith('.xml'):
            theme=E.fromstring(src.read(part))
            for e in theme.iter():
                if E.QName(e).localname in ('latin','ea','cs') and e.get('typeface') is not None or e.get('script') in ('Hans','Hant'):
                    e.set('typeface',face)
            updates[part]=E.tostring(theme)
    with ZipFile(destination,'w',ZIP_DEFLATED) as out:
        for n in src.namelist():
            if n not in removed: out.writestr(n,updates.pop(n) if n in updates else src.read(n))
        for n,data in updates.items(): out.writestr(n,data)
print('Noto character coverage:',{k:len(v) for k,v in usage.items()})
