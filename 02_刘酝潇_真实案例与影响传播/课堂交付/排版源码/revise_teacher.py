"""Edit the ten-slide industrial editorial deck using native PowerPoint objects."""
from pathlib import Path
import re
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Emu, Pt

root = Path(__file__).resolve().parents[2]
home = root/'课堂交付'
prs = Presentation(home/'第二部分_P11-P20_刘酝潇.pptx')
assert len(prs.slides)==10
OUT = home/'教师反馈修订版'
OUT.mkdir(exist_ok=True)
PAPER='F5F0E7'; INK='252522'; RED='A83121'; BASE='665C52'; LIGHT='E8DCCD'; COPPER='F1AD84'
def u(n): return Emu(round(n*9525))
def rgb(c): return RGBColor.from_string(c)
def text(s,x,y,w,value,size=21,color=INK,bold=False,font='Noto Sans SC'):
    box=s.shapes.add_textbox(u(x),u(y),u(w),u(45))
    t=box.text_frame
    t.margin_left=t.margin_right=t.margin_top=t.margin_bottom=0
    t.word_wrap=False
    r=t.paragraphs[0].add_run()
    r.text=value
    f=r.font; f.name=font; f.size=Pt(size); f.bold=bold; f.color.rgb=rgb(color)
    rp=r._r.get_or_add_rPr()
    for tag in ('ea','cs'):
        e=OxmlElement('a:'+tag); e.set('typeface',font); rp.append(e)
def rect(s,x,y,w,h,color):
    a=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,u(x),u(y),u(w),u(h))
    a.fill.solid();a.fill.fore_color.rgb=rgb(color);a.line.fill.background()
def line(s,x,y,X,Y,color=BASE,width=1):
    a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,u(x),u(y),u(X),u(Y))
    a.line.color.rgb=rgb(color); a.line.width=Pt(width)
def rows(s,x,y,labels,step=33,**kwargs):
    for i,v in enumerate(labels):text(s,x,y+i*step,1160-x,v,**kwargs)
def heading(s,page,title,kicker,src,dark=False):
    s.background.fill.solid();s.background.fill.fore_color.rgb=rgb('292723' if dark else PAPER)
    text(s,55,42,1100,kicker,13,COPPER if dark else RED,True)
    text(s,55,80,1160,title,37,PAPER if dark else INK,True)
    text(s,55,679,1080,src,11,LIGHT if dark else BASE)
    text(s,1180,677,72,f'P{page}',13,LIGHT if dark else BASE)
def image(s,file,x,y,w,h):
    from PIL import Image
    p=home/'排版源码/images'/file
    with Image.open(p) as im:a=im.width/im.height
    img=s.shapes.add_picture(str(p),u(x),u(y),u(w),u(h))
    if a>w/h: img.crop_left=img.crop_right=(1-(w/h)/a)/2
    else: img.crop_top=img.crop_bottom=(1-a/(w/h))/2

all_notes=(root/'speaker_notes.md').read_text(encoding='utf-8')
for page,s in enumerate(prs.slides,11):
    notes=re.search(rf'## P{page}\s+.*?\*\*讲稿\*\*　([^\n]+)',all_notes,re.S).group(1)
    s.notes_slide.notes_text_frame.text=notes
    for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
    if page==11:
        heading(s,page,'两起网络事件，两种能源中断机制','第二部分  /  刘酝潇','U1  E-ISAC / SANS 2016     C1  美国众议院听证 2021',True)
        for y,year,name,lines in [(213,'2015','乌克兰配电',['攻击者使用已有控制功能，断路器分闸。','供电路径被切断，部分配电客户失电。']),(413,'2021','科洛尼尔管道',['业务系统遭勒索，运营方为隔离威胁下令停运。','成品油运输中断，终端供应随后受影响。'])]:
            line(s,56,y,1224,y,'82776C')
            text(s,57,y+25,200,year,36,COPPER,True)
            text(s,270,y+25,900,name,26,PAPER,True)
            rows(s,270,y+78,lines,38,size=20,color=LIGHT)
    if page==12:
        heading(s,page,'三家区域配电企业发生供电中断','乌克兰  /  2015 年 12 月 23 日','U1 摘要、正文第 1 页     U2 印刷第 6 页')
        image(s,'ukraine.jpg',56,181,650,340)
        text(s,56,531,650,'乌克兰变电设施示意 · Novoklimov，2007 · CC BY 4.0',12,BASE)
        text(s,750,192,420,'约 22.5 万',55,RED,True)
        text(s,753,289,420,'配电客户失去供电',23,INK,True)
        rows(s,753,358,['涉及 3 家区域配电企业','各地停电约 1–6 小时','客户数与停电时长口径不同'],44,size=18)
        text(s,56,598,1168,'当天：开关操作与局部失电      →      人工送电      →      部分自动化能力仍受限',19,INK,True)
    if page==13:
        heading(s,page,'调查指向既有远程访问与控制功能','乌克兰  /  调查重建','U1 正文第 2–3、5–7 页     U3 事件公告')
        line(s,426,205,426,497,'82776C',2)
        for x,num,title,ls in [
            (56,'01','业务网络',['报告讨论了钓鱼附件与','BlackEnergy 3 的前期作用。','初始访问细节属于调查重建。']),
            (451,'02','跨域访问',['调查记录凭据滥用，','以及已有远程访问能力被利用。','各企业的具体路径存在差异。']),
            (848,'03','控制环境',['报告确认既有控制能力','被用于实际开关操作。','这种操作改变了设备状态。'])]:
            text(s,x,206,90,num,38,RED,True)
            text(s,x,275,365,title,26,INK,True)
            rows(s,x,341,ls,40,size=17)
        rect(s,56,526,1168,94,'292723')
        rows(s,78,543,['公开材料足以区分访问与控制操作。','现场网段、逐跳连接及三家企业是否采用同一过程，未获完整披露。'],34,size=16,color=PAPER)
    if page==14:
        heading(s,page,'断路器动作改变了供电路径','乌克兰  /  控制与电气过程','U1 正文第 3 页     N1 §2.3.2。图为教学简化。')
        for x,title in [(56,'HMI / SCADA'),(486,'RTU 现场终端'),(946,'断路器')]:
            text(s,x,200,330,title,23,INK,True)
        text(s,56,259,1168,'控制请求：操作界面下达指令    →    现场终端连接执行回路    →    开关动作',20,RED,True)
        text(s,56,311,1168,'状态反馈：控制中心核对结果    ←    RTU 回传开关位置及量测',18,'385964')
        line(s,56,368,1224,368)
        for y,label,color in [(421,'合闸',INK),(519,'分闸',RED)]:
            text(s,56,y-15,120,label,24,color,True)
            text(s,210,y-14,150,'上游电源',17)
            text(s,1015,y-14,130,'下游负荷',17)
            line(s,375,y+2,635,y+2,INK,3);line(s,735,y+2,989,y+2,INK,3)
            line(s,635,y+2,735 if y==421 else 713,y+2 if y==421 else y-35,color,3)
        text(s,56,604,1160,'下游只有这一条有效供电路径时，分闸会使其失电。可转供时还要看容量和安全条件。',17)
    if page==15:
        heading(s,page,'人工送电先恢复，远控仍可能受限','乌克兰  /  辅助破坏与运行恢复','U1 摘要、正文第 2–3、8–9 页')
        for y,tag,copy in [(191,'主机擦除','KillDisk 破坏主机数据，影响相关系统的恢复。'),(253,'通信设备','部分转换设备的固件遭破坏，影响远程通信和操作。'),(315,'客户热线','电话干扰增加客户报障困难。')]:
            text(s,57,y,240,tag,21,RED,True);text(s,294,y+1,900,copy,18)
            line(s,56,y+48,1224,y+48,'A79A8D')
        for x,name,ls in [(56,'现场送电',['人员到场，按规程人工操作。','用现场状态和负荷得电情况验收。']),(660,'远控恢复',['恢复主机和通信后核对现场开关位置。','控制中心的数据可信，才可考虑恢复远控。'])]:
            text(s,x,439,550,name,26,INK,True);rows(s,x,492,ls,37,size=17)
        text(s,58,623,1160,'现场送电和远控是两项验收。后者的核验要求为小组工程分析。',16,BASE)
    if page==16:
        heading(s,page,'科洛尼尔停运中断成品油运输','美国东部  /  2021 年 5 月','C1 Blount 书面证词 II、IV、V     C2 FBI 5 月 10 日声明     C4 EIA')
        image(s,'pipeline.jpg',56,184,519,366)
        text(s,56,560,510,'输油设施场景示意 · John Vachon / NARA',12,BASE)
        for y,d,copy in [(186,'5 月 7 日','业务系统发现勒索，公司决定停运。'),(314,'5 月 10 日','FBI 确认涉及 DarkSide 勒索软件。'),(442,'5 月 12 日晚','公司开始恢复管道服务。')]:
            text(s,616,y,585,d,26,RED,True);text(s,616,y+51,593,copy,19)
            line(s,616,y+98,1224,y+98,'A79A8D')
        text(s,56,618,1168,'管道运送汽油、柴油和航空燃料等成品油。重启后，各市场仍需等待油品到达。',17)
    if page==17:
        heading(s,page,'遗留 VPN 是企业网络的身份入口','科洛尼尔  /  入口与影响证据','C1 Carmakal 听证答问（印刷第 21 页）     C3 联合公告第 1–2 页')
        text(s,56,190,1120,'听证记录  /  远程接入',23,RED,True)
        rows(s,56,249,['一项原以为停用的遗留 VPN 配置仍能用于远程登录。','该配置当时未要求多因素认证，凭据获取方式尚未确定。'],44,size=21)
        line(s,56,359,1224,359,'82776C')
        text(s,56,397,1120,'联合公告  /  业务 IT 受到影响',23,RED,True)
        rows(s,56,455,['联合公告确认企业 IT 遭勒索。数据窃取是该团伙的常见手法。','公告未报告能够证实本次事件直接影响 OT 的迹象。'],45,size=21)
        text(s,56,622,1160,'入口配置、凭据来源与受影响资产分别需要证据，不能从 VPN 登录推定现场控制权。',16,BASE)
    if page==18:
        heading(s,page,'运营方的停运决定中断了运输','科洛尼尔  /  从 IT 事件到能源服务','C1 Blount 书面证词 II、IV、V     C3 联合公告     C4 EIA')
        for y,num,title,copy in [(178,'01','业务 IT 遭勒索','公司发现异常时，威胁的起点和波及范围尚不明确。'),(290,'02','运行风险无法排除','公司为隔离和遏制威胁，通知控制中心下达停运指令。'),(402,'03','停运使输送暂停','公司扫描系统并补做现场巡检，确认可以安全重启后逐步复运。'),(514,'04','管道重启后仍需补货','EIA 估算油品约每小时移动 5 英里。各地库存也影响到货前的供应。')]:
            text(s,56,y,110,num,27,RED,True);text(s,165,y,450,title,23,INK,True);text(s,165,y+49,1060,copy,18)
            line(s,56,y+94,1224,y+94,'A79A8D')
    if page==19:
        heading(s,page,'两案的分界在改变运行状态的那一步','对比  /  从入口、行为到恢复','U1 第 2–3 页     C1 听证证词     C3 联合公告     C4 EIA')
        rect(s,768,167,456,470,'292723')
        text(s,244,188,470,'乌克兰配电｜直接控制',24,RED,True)
        text(s,785,188,435,'科洛尼尔管道｜运营决策',23,COPPER,True)
        vals=[('初始对象','企业业务环境','远程接入与企业业务 IT'),('关键系统','既有控制软件与配电设备','企业 IT 与公司运行决策'),('攻击行为','滥用控制功能，执行分闸','在企业 IT 部署勒索软件'),('运行主体','攻击者实施开关操作','运营方决定暂停运输'),('中断机制','有效供电路径断开','公司停止成品油输送'),('实际后果','部分区域配电客户失电','下游市场等待货源补充'),('恢复重点','人工送电，核对远控可信度','安全重启，等待物流与补库')]
        for i,(k,left,right) in enumerate(vals):
            y=256+i*51
            line(s,56,y-8,1224,y-8,'A79A8D')
            text(s,56,y,180,k,17,INK,True)
            text(s,244,y,500,left,17,RED if i==3 else INK,i==3)
            text(s,785,y,425,right,17,COPPER if i==3 else PAPER,i==3)
    if page==20:
        heading(s,page,'控制可信与连续运行需要分别验证','交给第三部分  /  吴昀轩','依据 U1、C1 的案例归纳。',True)
        for y,num,t,ls in [(207,'01','设备操作需要可核验的授权',['核对操作者、目标设备和操作范围。','用现场状态确认动作结果，才能判断是否出现异常。']),(426,'02','IT 事件需要明确的恢复判断',['用可核实的运行状态决定继续运行、降级、停运或重启。','恢复演练应验证这些判断条件能否实际执行。'])]:
            text(s,58,y,160,num,44,COPPER,True);text(s,253,y,915,t,29,PAPER,True);rows(s,255,y+73,ls,42,size=20,color=LIGHT)
            line(s,56,y+170,1224,y+170,'82776C')

# Regenerated visible runs use the embedded open font. Extend its subset for the new Chinese text.
import collections
from zipfile import ZipFile, ZIP_DEFLATED
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from read_aloud_font import eot
import io
font_path=Path('C:/Windows/Fonts/NotoSansSC-VF.ttf')
chars=collections.defaultdict(set)
for slide in prs.slides:
    for sh in slide.shapes:
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                for r in para.runs: chars[bool(r.font.bold)].update(map(ord,r.text))
existing=io.BytesIO();prs.save(existing)
with ZipFile(existing) as src, ZipFile(OUT/'第二部分_P11-P20_教师反馈修订版.pptx','w',ZIP_DEFLATED) as dst:
    patches={f'ppt/fonts/noto{int(b)}.fntdata':eot(instantiateVariableFont(TTFont(font_path),{'wght':700 if b else 400},updateFontNames=True),chars[b]) for b in (False,True)}
    for name in src.namelist(): dst.writestr(name,patches.get(name,src.read(name)))
