"""Apply the reviewed second edition to the first authored pages (idempotent)."""
from pathlib import Path
import re
p=Path(__file__).resolve().parent/'svg_output'
def edit(name,changes):
    file=p/name
    value=file.read_text(encoding='utf-8')
    for old,new in changes:
        value=value.replace(old,new)
    file.write_text(value,encoding='utf-8')
edit('02_P12.svg',[('约 22.5 万客户经历区域配电中断','乌克兰三家配电企业遭遇停电'),('约受影响的配电客户数','约 22.5 万个配电客户受到影响')])
edit('02_P12.svg',[('约 22.5 万个配电客户受到影响','受影响配电客户数（约数）')])
file=p/'03_P13.svg'
value=file.read_text(encoding='utf-8')
a=value.index('<g id="power"')
b=value.index('<g id="footer"',a)
value=value[:a]+'''<g id="power" data-pptx-bounds="56 551 1168 86"><text x="56" y="601" font-size="24" font-weight="bold" fill="#178A83">一次供电线路</text><text x="309" y="601" font-size="24" fill="#142B46">上游电源</text><line x1="428" x2="715" y1="592" y2="592" stroke="#178A83" stroke-width="7"/><text x="740" y="601" font-size="24" fill="#142B46">断路器（合闸）</text><line x1="905" x2="1030" y1="592" y2="592" stroke="#178A83" stroke-width="7"/><text x="1055" y="601" font-size="24" fill="#142B46">下游负荷</text></g>
'''+value[b:]
file.write_text(value,encoding='utf-8')
file=p/'06_P16.svg'
value=file.read_text(encoding='utf-8')
a=value.index('<g id="power-recovery"')
b=value.index('<g id="insight"',a)
value=value[:a]+'''<g id="power-recovery" data-pptx-bounds="56 174 1168 148"><rect x="56" y="174" width="1168" height="146" fill="#F3F5F7"/><text x="78" y="226" font-size="32" font-weight="bold" fill="#178A83">恢复供电</text><text x="78" y="276" font-size="24" fill="#58697A">现场侧</text><circle cx="345" cy="233" r="9" fill="#178A83"/><line x1="355" x2="860" y1="233" y2="233" stroke="#178A83" stroke-width="4"/><circle cx="870" cy="233" r="9" fill="#178A83"/><text x="335" y="284" font-size="28" fill="#142B46">人员到场，人工操作</text><text x="862" y="284" font-size="28" fill="#142B46">客户重新获得电力</text></g>
<g id="remote-recovery" data-pptx-bounds="56 344 1168 183"><text x="78" y="397" font-size="32" font-weight="bold" fill="#142B46">恢复远控</text><text x="78" y="447" font-size="24" fill="#58697A">控制中心侧</text><circle cx="345" cy="402" r="9" fill="#E4A23A"/><line x1="355" x2="860" y1="402" y2="402" stroke="#E4A23A" stroke-width="4" stroke-dasharray="10 7"/><circle cx="870" cy="402" r="9" fill="#FFFFFF" stroke="#E4A23A" stroke-width="4"/><text x="335" y="452" font-size="28" fill="#142B46">主机、部分通信设备受损</text><text x="862" y="452" font-size="28" fill="#142B46">远程操作仍受限</text><text x="335" y="502" font-size="24" fill="#58697A">客户热线也受到干扰，增加了故障沟通的困难。</text></g>
'''+value[b:]
file.write_text(value,encoding='utf-8')
