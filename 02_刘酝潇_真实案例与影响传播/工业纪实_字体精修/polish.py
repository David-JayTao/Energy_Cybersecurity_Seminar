from collections import defaultdict
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys
from lxml import etree as E
from fontTools.ttLib import TTFont

source, reference, decoded, output = map(Path, sys.argv[1:])
P='http://schemas.openxmlformats.org/presentationml/2006/main'
A='http://schemas.openxmlformats.org/drawingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
q=lambda ns,tag:f'{{{ns}}}{tag}'
heading='猫啃网风雅宋'
heavy='思源宋体 CN Heavy'
body='微软雅黑'
small='等线'
faces={heading:{True:5},heavy:{True:6},body:{False:8,True:9},small:{False:2,True:3}}
# Text indices follow the existing reading order. Widths are design pixels.
edits={
1:{2:('两起事件呈现两种机制：直接控制与运营决策。',740),5:('直接控制：攻击者利用既有控制功能分闸，部分客户失去供电。',930),8:('运营决策：业务 IT 系统遭勒索后，运营方暂停运输以遏制威胁。',930)},
2:{4:('受影响的配电客户数（约）',360),7:('涉及 3 家区域配电企业，各地停电时长约 1–6 小时。',745)},
3:{1:('控制中心下达指令，RTU 转达至断路器；开关位置与量测经 RTU 返回。',1120)},
4:{6:('联合报告归纳了访问条件，各企业的过程存在差异。登录成功仍需核对设备操作权限。',1155),9:('攻击者改变开关状态，部分下游客户因此失去供电。',1040)},
5:{11:('能否转供取决于备用线路可用性、剩余容量和安全操作条件。',1080),12:('概念单线图，非事件现场拓扑　·　Kasztenny 与 Rostron，2019',850)},
6:{8:('远程监视与控制仍受限',326),9:('远控恢复需要修复主机与通信设备；热线干扰另增沟通困难。',825),11:('核对账号权限、控制配置与通信结果，并用现场开关位置交叉确认。',1080)},
7:{6:('只读账号可查看状态，单站与跨站权限对应不同的操作范围。',680),8:('核对供电拓扑和备用路径，判断可转供的负荷及失电范围。',680),10:('人员到场、站点距离、通信和工具决定了现场恢复的速度。',680)},
8:{8:('公开证据支持运营方主动停运，未证实攻击者直接操纵泵阀。',640),11:('开始恢复输送后，运输时间和各地库存影响燃料抵达终端。',640)},
9:{7:('初始受影响系统',174),13:('控制功能遭滥用，开关状态改变',475),18:('入侵范围不明，运营方隔离威胁',410),20:('燃料管道运输中断',405)},
10:{4:('乌克兰配电：核对操作者权限、目标设备和实际开关位置。',950),7:('科洛尼尔管道：用可核实的风险和现场信息判断降级、停运或重启。',950)}
}
title_indexes={1:{1},2:{6},3:{0},4:{0},5:{0},6:{0},7:{0,1,2,3},8:{1},9:{0},10:{0}}
emph={1:{3,6},2:{2,3},4:{8},5:{10},6:{4,8},8:{6},9:{3,4,14,19},10:{2,3,5,6}}
# Read cmap and editable-embedding permission from decoded reference binaries.
fonts={}
for face,styles in faces.items():
 for bold,i in styles.items():
    font=TTFont(decoded/f'font{i}.fntdata.ttf')
    assert font['OS/2'].fsType & 0x206 == 0, (face,font['OS/2'].fsType)
    fonts[face,bold]=font
usage=defaultdict(set)
with ZipFile(source) as src, ZipFile(reference) as ref:
 patches={}
 for i in range(1,11):
    key=f'ppt/slides/slide{i}.xml'
    doc=E.fromstring(src.read(key))
    texts=doc.findall('.//a:r/a:t',{'a':A})
    for j,t in enumerate(texts):
        run=t.getparent()
        rp=run.find(q(A,'rPr'))
        size=int(rp.get('sz'))
        sp=next(e for e in t.iterancestors() if e.tag==q(P,'sp'))
        ext=sp.find('./p:spPr/a:xfrm/a:ext',{'p':P,'a':A})
        original_width=int(ext.get('cx'))/9525
        limit=original_width+9
        if j in edits.get(i,{}):
            t.text,limit=edits[i][j]
        if (i,j) in {(7,6),(7,8),(7,10),(8,8),(8,11)}:
            rp.set('sz',str(size-120))
            size-=120
        face,bold=(heading,True) if j in title_indexes[i] else (heavy,True) if j in emph.get(i,set()) else (small,False) if size<=1500 else (body,rp.get('b')=='1')
        font=fonts[face,bold]
        cmap=font.getBestCmap()
        plain=set(map(ord,t.text))
        missing=plain-cmap.keys()
        if missing and face==heading:
            face=heavy
            font=fonts[face,bold]
            cmap=font.getBestCmap()
            missing=plain-cmap.keys()
        assert not missing,(i,j,face,''.join(map(chr,missing)))
        usage[face,bold].update(plain)
        for tag in ('latin','ea','cs','sym'):
            el=rp.find(q(A,tag))
            if el is None: el=E.SubElement(rp,q(A,tag))
            el.set('typeface',face)
        rp.set('b','1' if bold else '0')
        if j in edits.get(i,{}):
            widths=font['hmtx'].metrics
            width=sum(widths[cmap[ord(c)]][0] for c in t.text)/font['head'].unitsPerEm*size/75
            assert width<=limit,(i,j,round(width),limit,t.text)
            ext.set('cx',str(round(limit*9525)))
        elif face in (heading,heavy):
            widths=font['hmtx'].metrics
            w=sum(widths[cmap[ord(c)]][0] for c in t.text)/font['head'].unitsPerEm*size/75
            if i==2 and j==3:
                off=ext.getparent().find(q(A,'off'))
                off.set('x',str(319*9525))
            if i==2 and j==2:
                limit=251
            else:
                limit=max(original_width,w+10)
            ext.set('cx',str(round(limit*9525)))
    patches[key]=E.tostring(doc)
 pres=E.fromstring(src.read('ppt/presentation.xml'))
 pres.set('embedTrueTypeFonts','1')
 pres.set('saveSubsetFonts','0')
 refpres=E.fromstring(ref.read('ppt/presentation.xml'))
 lst=E.Element(q(P,'embeddedFontLst'))
 # Embedded-font list precedes custom shows, default text style and extensions.
 later={'custShowLst','photoAlbum','custDataLst','defaultTextStyle','modifyVerifier','extLst'}
 index=next((j for j,e in enumerate(pres) if E.QName(e).localname in later),len(pres))
 pres.insert(index,lst)
 relname='ppt/_rels/presentation.xml.rels'
 rel=E.fromstring(src.read(relname))
 refrel={e.get('Id'):e for e in E.fromstring(ref.read(relname))}
 ct=E.fromstring(src.read('[Content_Types].xml'))
 refct=E.fromstring(ref.read('[Content_Types].xml'))
 default=next(e for e in refct if e.get('Extension')=='fntdata')
 if not any(e.get('Extension')=='fntdata' for e in ct):
    ct.insert(0,deepcopy(default))
 for item in refpres.findall('.//'+q(P,'embeddedFont')):
    face=item[0].get('typeface')
    if face not in faces: continue
    entry=deepcopy(item)
    for style in list(entry)[1:]:
        bold=E.QName(style).localname=='bold'
        if (face,bold) not in usage:
            entry.remove(style)
            continue
        old=refrel[style.get(q(R,'id'))]
        new=deepcopy(old)
        rid='rIdEmbeddedFont'+str(faces[face][bold])
        new.set('Id',rid)
        rel.append(new)
        style.set(q(R,'id'),rid)
        path='ppt/'+new.get('Target')
        patches[path]=ref.read(path)
    lst.append(entry)
 patches.update({'ppt/presentation.xml':E.tostring(pres),relname:E.tostring(rel),'[Content_Types].xml':E.tostring(ct)})
 with ZipFile(output,'w',ZIP_DEFLATED) as out:
    for n in src.namelist(): out.writestr(n,patches.pop(n) if n in patches else src.read(n))
    for n,b in patches.items(): out.writestr(n,b)
for role,cps in usage.items():
 f=fonts[role]
 print(role,'used characters',len(cps),'font cmap',len(f.getBestCmap()),'fsType',hex(f['OS/2'].fsType))
