<!-- ppt-master-schema: design-spec/v1 -->
# 能源网络安全第二部分 - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | energy_part2 |
| Canvas Format | PPT 16:9, 1280×720 |
| Page Count | 10 |
| Primary Language | zh-CN |
| Target Audience | 东南大学能源互联网课程教师与本科生，无工业控制先修要求 |
| Communication Intent | 解释网络访问如何经过控制操作或运行决定影响能源服务，再提出两个技术问题 |
| Desired Audience Outcome | 听众能解释控制与电力的区别，并识别两起事件改变运行状态的主体 |
| Core Message / Ask / Action | 实际控制动作与运营决定，是网络事件连接能源运行的关键环节 |
| Delivery Context | 课堂现场投影，刘酝潇主讲约12–14分钟 |
| Artifact Afterlife | 合并进全组三十页，原生编辑、备注排练、PDF查阅与源文件复现 |
| Reading Mode | presentation |
| Content Strategy | 保留新版P11–P20顺序、事实和技术限定；精简上屏文字并调整讲稿指图语言 |
| Design Style | 工程图解与案例摄影；自主自由设计 |
| AI Image Acquisition Path | not applicable |
| Generation Mode | continuous |
| Spec Refinement | disabled |
| Speaker Notes | enabled — 用户明确要求逐页备注 |
| Custom Animations | disabled — 合并课堂演示，采用静态完整页面 |
| Narration Audio | disabled — 现场主讲 |
| Created Date | 2026-12-05 |

用户已明确委托自主设计，无需问卷或阶段确认。采用Default完整工作流，设计深度complete。内部Slide01–10对应全组P11–P20，不增加封面。

三种完整构思：A 工程图解与案例摄影，以正常系统、权限、开关、恢复逐层解释，照片建立真实基础设施尺度；B 案例报道，以新闻式大图与边注串联事实，技术内容集中成视觉插页；C 控制室白板，以同一条供电路径反复改变状态，案例照片作为局部背景。选A：既适合无先修听众，又能给P13–P16足够解释空间。三种均保留用户配色与中文无衬线字体；A/B用Arial数字与微软雅黑正文，C全微软雅黑。均不制作AI历史照片，若需要辅助插画则采用清楚线条、平面材质、轻微空间层次的教学场景。

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| Dimensions | 1280 × 720 |
| viewBox | `0 0 1280 720` |
| Margins | 56 px；照片允许出血 |
| Content Area | x56–1224，y150–640；来源置于底部 |

## III. Visual Theme

### Theme Style

- **Mode**: custom
- **Mode References**: instructional
- **Mode Behavior**: 两路径概览之后，先以正常控制链建立参照，再依次解释身份、动作、电气后果、恢复，最后用管道案例对照并交接两个问题。
- **Visual style**: custom
- **Visual Style References**: editorial, swiss-minimal
- **Visual Style Behavior**: 用编辑式不对称分栏、精确对齐和大字号数字组织证据；用大幅工程图、细线和留白表达关系。照片仅在案例背景页占大幅，图解页保持浅底，起止页用藏蓝色场。中文无衬线及粗细对比服从用户要求。
- **Theme**: 工程、能源设施、真实案例
- **Tone**: 准确、直接、平静

### Color Scheme

| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #FFFFFF | 主体浅底 |
| Secondary background | #F3F5F7 | 功能域及对照背景 |
| Primary | #142B46 | 标题与深色场 |
| Accent | #178A83 | 供电与可信运行 |
| Secondary accent | #E4A23A | 事件与关键动作 |
| Body text | #26384A | 正文 |
| Secondary text | #58697A | 限定与来源 |
| Divider | #CED7DF | 分隔、备用路径 |
| Feedback | #376D9A | 状态反馈，与橙色控制分开 |

## IV. Typography System

### Font Plan

| Role | Character (Reference) | Primary | English if non-English | Fallback tail |
| --- | --- | --- | --- | --- |
| Title | 工程无衬线粗体 | Microsoft YaHei | Arial | sans-serif |
| Body | 清晰无衬线 | Microsoft YaHei | Arial | sans-serif |

- **Title stack**: Microsoft YaHei, Arial
- **Body stack**: Microsoft YaHei, Arial

### Font Size Hierarchy

| Purpose | Anchor Size (px) |
| --- | ---: |
| Body | 28 |
| Title | 44 |
| Subtitle | 32 |
| Lead | 36 |
| Annotation | 24 |
| Footnote | 14 |
| Kicker | 18 |
| Display | 80 |

对应正文21pt，标题33pt，图注18pt，来源10.5pt。微软雅黑、Arial已在本机C:/Windows/Fonts验证。目标环境Windows PowerPoint；不嵌入字体。

## V. Layout Principles

### Deck-wide Direction

- **Hierarchy direction**: 一个主张、一个主要视觉，先看到动作主体，再看后果。
- **Composition tendency**: 图解横向展开；电气前后与恢复双轨纵向对照；摄影案例采用非对称分栏。
- **Cross-page continuity**: 橙色动作、青绿供电、蓝色反馈。每页保留全组页码P11–P20。
- **Spacing posture**: P11/P20疏朗，P13/P15图为主，其余按事实密度排布。
- **Spacing anchors**: page margin 56; block gap 28; column gutter 40; corner radius 0; body leading 42 px。

## VI. Icon Usage Specification

- **Primary bundled library**: tabler-outline
- **Stroke Width**: 2

| Icon Path | Suitable Scenarios |
| --- | --- |
| tabler-outline/user | 运行人员、运营决定 |
| tabler-outline/device-desktop | 人机界面 |
| tabler-outline/server | 控制服务与现场终端 |
| tabler-outline/building-factory-2 | 基础设施与下游负荷 |
| tabler-outline/key | 凭据与权限 |
| tabler-outline/plug-connected | 供电连接 |

## VII. Visualization Reference List

| Page | Family | Template | Usage |
| --- | --- | --- | --- |
| P09 | table | comparison_matrix | 五维比较两条传播路径，原生表格 |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Image pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| substation.jpg | 1600×1000 | 1.6 | P12建立电力设施场景 | Photo | 左侧数字与日期，右侧工程设施照片 | adaptive | web | Sourced | 室外真实变电设施，能辨识设备与线路，横幅清晰；通用场景而非2015事件现场 | none | hero_page |
| pipeline.jpg | 1600×1000 | 1.6 | P18建立燃料管道场景 | Photo | 左侧竖向照片，右侧运营决策路径 | adaptive | web | Sourced | 真实石油管道、阀门或管线设施，主体清楚，标为通用设施而非2021事故现场 | none | hero_page |

## IX. Content Outline

### Part 1: 真实案例与影响传播

#### Slide 01 - P11 两条传播路径

- **Audience move**: 从账号风险转向实际改变运行的主体与环节。
- **Relationships**: contrast两种机制；order控制能力、攻击者操作、配电中断；order IT勒索、运营方停运、运输受限。
- **Composition**: 深色开场，两条等权纵向路径并列，动作主体突出。
- **Title**: 网络入侵，怎样改变能源运行？
- **Core message**: 追踪谁改变了运行状态。
- **Content**: 2015乌克兰，控制功能被滥用，攻击者非授权操作，开关动作，局部配电中断；2021Colonial，IT勒索，运营方隔离与停运，燃料运输受限。来源R02、R07。

#### Slide 02 - P12 乌克兰事件背景

- **Audience move**: 明确事件的日期、对象、规模与恢复边界。
- **Relationships**: membership日期与规模属于同一事件；order供电中断、恢复供电、自动化仍受限。
- **Composition**: 左侧真实设施照片，右侧225000视觉数字，底部简短事件进程。
- **Title**: 22.5万客户经历区域配电中断
- **Core message**: 2015年12月23日，3家区域配电企业受影响。
- **Content**: 约225000个客户；不同受影响区域停电约1–6小时；供电恢复后自动化仍受限。客户不等于居民人数。进程非时间比例，来源R02摘要、R03正文6页。
- **Images**: substation.jpg，通用电力设施，非事件现场。

#### Slide 03 - P13 正常控制关系

- **Audience move**: 从软件界面理解到现场执行及反向状态核验。
- **Relationships**: parent SCADA包含HMI交互与监控功能；order运行人员、HMI/SCADA、通信、RTU、断路器；link现场状态反向反馈；link电源经断路器连接用户。
- **Composition**: 大幅三域关系图，控制与反馈分道，底部独立电气线路。
- **Title**: 控制请求经过现场终端，才改变设备
- **Core message**: 控制与反馈走通信链路，供电走电气线路。
- **Content**: IT办公业务与OT受控边界；运行人员使用HMI，SCADA组织数据采集与控制；RTU等现场终端连接执行回路，断路器改变通断；状态和量测返回。典型配电控制架构示意，非2015年事件现场完整拓扑。R01 2.3、2.3.2。

#### Slide 04 - P14 入侵到控制

- **Audience move**: 分清通信可达、身份验证与实际操作能力。
- **Relationships**: order业务网络立足、凭据与远程访问、进入控制环境、非授权控制操作、开关动作与停电；前半研究归纳，后半报告支持。
- **Composition**: 横向四段链，研究归纳区与已报告操作区通过线型区分。
- **Title**: 访问权限，怎样变成设备操作能力？
- **Core message**: 正常控制功能也会被非授权使用。
- **Content**: 初始访问：业务网络立足；身份权限：凭据与远程访问；控制环境：使用既有软件与HMI；非授权操作：开关动作与停电。网络可达、账号能登录、能够操作分别判断。不同企业访问方式存在差异，非同一站点唯一链条。R02正文1–3、5–9。

#### Slide 05 - P15 断路器与供电

- **Audience move**: 理解连接状态改变即可中断服务，并指出备用条件。
- **Relationships**: contrast同一馈线合闸与分闸；link电源、断路器、下游负荷；备用未投入，唯一有效路径断开则失电。
- **Composition**: 左侧上下同构电气图，右侧解释唯一有效路径与转供条件。
- **Title**: 唯一有效供电路径断开，下游失电
- **Core message**: 无需先损坏设备，开关状态改变就能中断服务。
- **Content**: 合闸时触点连续、下游有电；分闸后真实间隙、下游失电；备用未投入。转供取决于备用可用、容量与安全操作。保护与联锁不自动等于网络操作授权核验。教学电气关系，非真实站点拓扑。R01、R02、P2A。

#### Slide 06 - P16 两种恢复

- **Audience move**: 将用户有电与可信远程监控区分为两个恢复目标。
- **Relationships**: contrast供电恢复与控制恢复；link现场人工操作支撑供电，主机及通信受损妨碍远控；电话干扰影响客户联系，为旁支。
- **Composition**: 两条恢复轨道，不按长度编码时间；下方区分报告事实与本组工程启示。
- **Title**: 恢复供电之后，还要恢复可信控制
- **Core message**: 用户重新有电，控制中心仍可能无法可靠遥控。
- **Content**: 报告事实：人工等方式恢复供电，自动化仍受限制；部分主机和通信设备受损妨碍远控。电话干扰另影响客户联系。工程启示：核验账号、配置、通信和现场状态。人工依赖到场人员、本地能力和规程；不编造控制恢复日期。R02摘要v、正文8–9；R01。

#### Slide 07 - P17 影响条件

- **Audience move**: 从入侵规模转向权限范围、供电条件和恢复能力的具体判断。
- **Relationships**: link权限与可操作对象；link负荷备用与失电范围；link人员通信与持续时间；三项共同约束实际后果。
- **Composition**: 三条宽幅条件到后果映射，左侧大编号、右侧结果，不重复攻击链。
- **Title**: 影响范围取决于权限、供电与恢复条件
- **Core message**: 同样的入侵，不会产生同样的运行后果。
- **Content**: 能操作一个对象还是多个站点？备用路径与转供容量够不够？现场人员与通信能否支撑恢复？分别判断可操作范围、实际失电范围、持续时间。本组工程分析，不是2015各站参数还原。R01、R02。

#### Slide 08 - P18 Colonial

- **Audience move**: 理解运营方决策作为IT事件到能源影响的关键环节。
- **Relationships**: order IT勒索、范围不确定、运营方隔离与停运、运输受限；order5月7日停运、排查、5月12日晚开始恢复服务，终端供应另有物流时差。
- **Composition**: 左侧管线照片与日期，右侧突出的运营决定及短流程。
- **Title**: IT勒索通过停运决定，影响燃料运输
- **Core message**: 2021 Colonial：改变运行状态的是运营方。
- **Content**: 2021年5月7日发现IT勒索；为隔离、遏制及防止威胁扩展至OT主动停运；5月12日晚开始恢复管道服务，供应恢复仍需运输时间。未证实攻击者直接操纵泵阀。遗留VPN与MFA留备注。R07 Blount II、IV；R08。
- **Images**: pipeline.jpg，通用燃料管线设施，非事件现场。

#### Slide 09 - P19 路径比较

- **Audience move**: 能根据主体与证据区分直接控制影响和间接运行影响。
- **Relationships**: contrast两案例的初始问题、影响传递、改变运行者、影响对象、恢复重点。
- **Composition**: 全幅五行对照表，动作主体行强调，底部路径名称收束。
- **Title**: 相似的中断结果，需要不同的因果证据
- **Core message**: 乌克兰核查控制操作，Colonial核查停运依据。
- **Content**: 初始问题：业务网络入侵/IT勒索；影响传递：控制权限及开关操作/风险判断与隔离停运；改变运行者：攻击者非授权操作/运营方决定停运；影响对象：区域配电供电/燃料运输服务；恢复重点：送电与可信控制/运行安全与分阶段重启。直接控制影响/间接运行影响。两类主要机制非穷尽，可并存。R02、R07、R08。
- **Visualization**: paths-compare：两案例×五维定性比较表，table/comparison_matrix。
- **Native-ready**: paths-compare=yes

#### Slide 10 - P20 技术交接

- **Audience move**: 把事件理解转为第三部分可验证的两个技术问题。
- **Relationships**: link控制功能滥用与操作可信；link远控及业务受损与可靠恢复；两问题共同指向安全运行。
- **Composition**: 深色收束，两个问题大字号并列，下方给出验证证据。
- **Title**: 下一步：核验操作，可靠恢复
- **Core message**: 防御技术应回应具体传播环节，并接受运行验证。
- **Content**: 问题一账号能登录时，怎样核对操作对象、授权及现场反馈？问题二IT或远程控制受损时，依据什么降级、停运和重启？验证方向为可追溯异常线索、可信状态、恢复演练。交接吴昀轩，技术效果仍需证据。本组提炼，R01、R02、R07。

## X. Speaker Notes Requirements

- **Generation**: enabled
- **Filename**: match each SVG filename under notes/
- **Content**: 以本目录2026-11-10正式讲稿为依据，按最终图的位置及颜色调整指图语言，所有定量事实与限定保持；文末附参考文献及照片来源，不计口播。
- **Total duration**: 约12–14分钟，最终按实写讲稿重新计算，注明估算而非真人排练。
- **Notes style**: 本科生自然讲解，先定义，再指图，再解释条件。
- **Presentation purpose**: 用两起真实事件讲透控制动作和运行决定。
