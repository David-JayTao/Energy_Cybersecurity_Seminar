from pathlib import Path
import re

p = Path(__file__).resolve().parent
old = p.parent / 'PPT_终版交付' / 'energy_part2_ppt169_20261205'
titles = [
    ('能源运行为什么会中断？', '识别直接控制和运营决定两条路径'),
    ('乌克兰区域配电中断', '读出客户口径、影响时长和恢复边界'),
    ('典型配电控制系统', '追踪控制流、反馈流和一次供电'),
    ('能登录，怎样变成能操作？', '区分访问条件与已记录操作'),
    ('分闸后，下游何时失电？', '根据有效供电路径判断停电条件'),
    ('用户重新有电，远控仍可能受限', '分别判断送电和远控恢复'),
    ('影响会扩到哪里？又会持续多久？', '用权限、供电与恢复条件解释差异'),
    ('为什么决定停运管道？', '按时间和证据核对运营决策'),
    ('谁改变了运行状态？', '沿五条基线比较两起事件'),
    ('把两个问题交给下一部分', '提出核验操作和恢复决策的问题'),
]
extra = {
    14: '这里可以用三个问题检查推论：网络能否连通，身份能否通过校验，权限能否对这个设备实施这类操作。三个问题需要各自的证据。',
    15: '所以现场需要同时核对开关位置和供电拓扑，仅凭一条状态消息无法算出受影响的用户范围。',
    16: '如果现场记录和控制中心显示不一致，就需要先解释差异，才能把远程操作重新纳入常规运行。',
    18: '课堂上可把恢复分成两个观察点：管道何时开始输送，以及燃料何时抵达终端。两者之间还有运输和库存环节。',
}
sample = p.parent / '工业纪实_三页样板'
spec = ['# 工业纪实 P11–P20', '## IX. Content Outline']
notes = ['# P11–P20 逐页演讲备注']
units = 0
for j, (title, purpose) in enumerate(titles, 1):
    page = j + 10
    spec.append(f'#### Slide {j:02d} - P{page} {title}\n\n- **Audience move**: {purpose}。\n- **Relationships**: {purpose}。')
    source = sample / 'notes' / f'P{page}.md' if page in (12,13,19) else old / 'notes' / f'{j:02d}_P{page}.md'
    script = source.read_text(encoding='utf-8').strip()
    script = script.replace('图里的连线', '这两行案例').replace('图上前半段用虚线表示研究归纳，后半段的控制操作和停电结果有报告支持', '页面上方的虚线提示这是调查归纳，下方深色区域对应报告记载的操作和停电结果')
    additions = extra.get(page)
    if additions:
        sentences = re.split('(?<=。)', script)
        sentences.insert(-2 if len(sentences)>2 else 1,additions)
        script=''.join(sentences)
    (p/'notes'/f'P{page}.md').write_text(script+'\n',encoding='utf-8')
    count = len(re.findall(r'[\u3400-\u9fff]|[A-Za-z0-9]+',script))
    units += count
    notes.append(f'## P{page}　{title}\n\n预计 {round(count/280*60+5)} 秒。\n\n{script}')
(p/'design_spec.md').write_text('\n\n'.join(spec),encoding='utf-8')
duration = round(units/280*60+50)
notes[0] += f'\n\n共 {units} 个朗读单位，按每分钟 280 个单位、每页 5 秒指图停顿，预计 {duration//60} 分 {duration%60} 秒。'
(p/'逐页演讲备注.md').write_text('\n\n'.join(notes),encoding='utf-8')
print(units, duration)
lock=(sample/'spec_lock.md').read_text(encoding='utf-8')
lock=re.sub(r'(?s)## images.*?(?=## pptx_structure)', '## images\n- p02: images/ukraine.jpg | source=web | crop=adaptive\n- p08: images/pipeline.jpg | source=web | crop=adaptive\n\n## page_rhythm\n'+''.join(f'- P{i:02d}: {r}\n' for i,r in enumerate(('anchor','breathing','dense','dense','dense','dense','breathing','dense','dense','anchor'),1))+'\n',lock)
(p/'spec_lock.md').write_text(lock,encoding='utf-8')
