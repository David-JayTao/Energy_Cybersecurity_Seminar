<!-- ppt-master-schema: spec-lock/v1 -->
# Execution Lock

## canvas
- viewBox: 0 0 1280 720
- format: ppt169

## communication
- primary_language: zh-CN
- audience: 能源互联网课程教师与本科生
- objective: 让听众解释控制到供电的关系，并以主体和证据区分两条运行影响路径。
- core_message: 网络事件通过实际控制动作或运营决定影响能源运行。
- consumption_mode: presentation

## mode
- mode: custom
- mode_references: instructional
- mode_behavior: 以正常系统为参照，依次解释访问、动作、电气后果和恢复，再作案例对照。

## visual_style
- visual_style: custom
- visual_style_references: editorial, swiss-minimal
- visual_style_behavior: 工程图为主，编辑式分栏与大数字建立层级，案例用真实照片，技术图用平面浅色场、留白与细线。中文无衬线粗细对比。

## colors
- background: #FFFFFF
- secondary_bg: #F3F5F7
- primary: #142B46
- accent: #178A83
- secondary_accent: #E4A23A
- body_text: #26384A
- secondary_text: #58697A
- divider: #CED7DF
- feedback: #376D9A

## typography
- font_family: Microsoft YaHei, Arial
- title_family: Microsoft YaHei, Arial
- body_family: Microsoft YaHei, Arial
- body: 28
- title: 44
- subtitle: 32
- lead: 36
- annotation: 24
- footnote: 14
- kicker: 18
- display: 80

## icons
- library: tabler-outline
- stroke_width: 2
- inventory: tabler-outline/user, tabler-outline/device-desktop, tabler-outline/server, tabler-outline/building-factory-2, tabler-outline/key, tabler-outline/plug-connected

## images
- p02: images/substation.jpg | source=web | crop=adaptive
- p08: images/pipeline.jpg | source=web | crop=adaptive

## page_rhythm
- P01: anchor
- P02: breathing
- P03: dense
- P04: dense
- P05: dense
- P06: dense
- P07: breathing
- P08: dense
- P09: dense
- P10: anchor

## page_visualizations
- P09: table/comparison_matrix

## pptx_structure
- mode: flat

## forbidden
- `mask`, `<style>`, `class`, external CSS, `<foreignObject>`, `textPath`, `@font-face`, `<animate*>`, `<set>`, `<script>` / event attributes, `<iframe>`
- HTML named entities in text; write typography as raw Unicode and escape XML reserved characters
- 不要大面积发光边框。 (user)
- 不要让每页都变成相同的卡片网格。 (user)
- 不要额外添加独立封面、目录页或附录页，避免影响全组既定的30页结构。 (user)
