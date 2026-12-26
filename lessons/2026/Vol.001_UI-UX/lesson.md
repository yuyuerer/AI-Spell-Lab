# Vol.001 · UI/UX 与视觉设计
## 同一个数，能用吗？

[学习路线](../../../curriculum/roadmap.md) · [五张图](assets/README.md) · [复制提示词](prompts.md) · [自测](quiz.md) · [资料](references.md)

2026-12-26 修订 · 10 个术语 · 案例数据均为虚构

你打开一条汽车仿真记录，准备把 Cd 写进方案对比表。计算进程已经退出，求解器却报告未收敛。先看下面两张卡片。**哪一张能帮你决定下一步做什么？**

<img src="assets/case.png" width="480" alt="A 只显示计算结束和 Cd 0.310，B 同时显示未收敛、暂定值和查看残差记录入口">

A 突出了 0.310，却没说结果是否可用于比较。B 让你先去核查记录。这里 UI 指可见的读数、标签和按钮，UX 还包括读者能否判断状态、找到证据并避免误用数据。若接口没有返回收敛状态，应显示“状态未知”，不能由前端猜测。

**先自己写一句改版需求。** 暂时不要用“高级感”“科技风”。读完后，检查你的指令能否让另一个人复现 B 的关键变化。

## 从症状选词

| 看见的问题 | 先考虑 | 验收问题 |
|---|---|---|
| 数字醒目，限制条件却被漏读 | 视觉层级、对比 | 去掉颜色还能读懂状态吗？ |
| 页面很空，图却很小 | 留白、模块化网格、响应式设计 | 调整窗口后，图例仍跟着图吗？ |
| 参数太多，操作找不到 | 极简设计、渐进式披露 | 低频功能仍能找到吗？ |
| 页面看似统一，按钮却像标签 | 扁平化、渐变、设计令牌 | 键盘操作时能辨认焦点吗？ |

下文的字号、间距和断点是练习参数。WCAG 的阈值另有适用条件，见[规范来源](references.md#r5)。按章节学习，图鉴编号沿用初版，方便查图。

## 第一步 · 让读者同时看到数值和限制

把状态从卡片底部移到数字旁边改变了阅读顺序。只加深文字颜色能改善辨认，却无法保证两者一起被读到。

<a id="visual-hierarchy"></a>

### 01 · Visual Hierarchy｜视觉层级

- **类别与定义：** 设计原则。利用大小、字重、颜色、位置与分组引导视线，使首要信息先被识别。
- **原理与特征：** 先定义任务优先级，再给主信息更强的视觉信号；次级信息使用较弱但可读的样式。视觉焦点应和业务焦点一致。
- **典型场景：** 仪表盘 Cd 值、主行动按钮、模型生成结果、报告摘要。
- **相近概念区别：** 它管理注意力顺序，不等于信息架构（内容如何组织）；层级不是单纯把标题放大。
- **正例：** 把 Cd 0.310 和“未收敛”放在同一视区，工况放在下方。
- **反例：** 所有数值同字号、都使用亮色，导致无从判断关注重点。
- **如何用于 AI 需求：** 先写读者要同时看到的两件事，再分配字号。此处把 Cd 和可信状态放在同一区域。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 建立三级视觉层级：核心指标 32px/semibold，模块标题 18px，说明文字 14px；唯一主按钮用强调色，保留次级文本可读对比度。
- **English prompt:** Create three levels of visual hierarchy: 32px semibold key metric, 18px section headings, 14px supporting text. Reserve the accent color for the single primary action and preserve readable contrast.
- **限制与误区：** 数值仅是本例起点；密集工作台与移动场景应调整。不可把警告或必要标签当装饰隐藏。
- **参考：** [R1](references.md#r1)、[R2](references.md#r2)

</details>

<a id="contrast"></a>

### 04 · Contrast｜对比

- **类别与定义：** 设计原则／可访问性约束。通过色彩、亮度、尺寸、形状等差异区分元素；文本亮度对比度可量化。
- **原理与特征：** 视觉对比强调差异；可访问性对比以文字与背景相对亮度比衡量。WCAG 2.2 AA 正常文本通常至少 4.5:1，大文本至少 3:1，存在例外。
- **典型场景：** 小字号工况单位、图例、错误提示、按钮与背景、科研图的不同系列。
- **相近概念区别：** Visual Hierarchy 用对比建立阅读顺序；contrast 本身是差异。饱和度高不保证相对亮度差足够。
- **正例：** 深色文字配淡背景，状态同时用文字与图标；图例有可读数字。
- **反例：** 浅灰小字在白底上，红绿状态仅凭色彩区分。
- **如何用于 AI 需求：** 把页面转成灰度再读一次。若丢失状态含义，补上文字，再测正文对比度。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 正文及必要文本检查 WCAG 2.2 AA 对比度；常规文本至少 4.5:1，大文本至少 3:1（按规范定义与例外）；状态另用文字或图标，不只依靠颜色。
- **English prompt:** Check WCAG 2.2 AA text contrast: at least 4.5:1 for normal text and 3:1 for large text, subject to defined exceptions. Include text or icons for state, not color alone.
- **限制与误区：** 达成单一比值不等于完整无障碍合规；组件边界、键盘导航、焦点和非文本对比另需检查。
- **参考：** [R2](references.md#r2)、[R5](references.md#r5)

</details>

## 第二步 · 把空间还给结果图

先检查空白来自图片本身、容器内边距还是固定高度。只有后两种可以直接从布局入手。

<a id="negative-space"></a>

### 02 · Negative Space / White Space｜负空间／留白

- **类别与定义：** 设计原则。元素周围与之间有意保留的空间；不要求白色，是版面结构的一部分。
- **原理与特征：** 借助邻近关系将同类内容聚合、隔离无关区域并降低视觉噪声；控制组内小间距、组间大间距。
- **典型场景：** 表单、卡片、数据图例、报告图文编排。
- **相近概念区别：** Padding 是容器内边距、margin 是外部间距；留白是感知与构图目标，可由多种属性实现。
- **正例：** 图例内部 8px，图与图例 16px，独立模块 32px。
- **反例：** 只把间距全局乘二；结果视口留大片空白却挤压核心图像。
- **如何用于 AI 需求：** 说明哪两个元素要靠近。例如图和图例同组，导出操作独立成组。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 使用有目的的留白：组内 8px、相关区块 16px、独立章节 32px；将空余空间优先让给结果画布，禁止为了留白而截断信息。
- **English prompt:** Use purposeful negative space: 8px within groups, 16px between related blocks, 32px between sections. Give remaining space to the result canvas; never hide information just to create whitespace.
- **限制与误区：** 留白与信息密度存在权衡；不等于删除数据，密集表格也能通过间距形成层级。
- **参考：** [R2](references.md#r2)、[R3](references.md#r3)

</details>

<a id="modular-grid"></a>

### 03 · Modular Grid｜模块化网格

- **类别与定义：** 布局方法。由重复行、列和间隔构成的对齐体系，多个模块可跨格组合。
- **原理与特征：** 以列宽、行高、gutter、边距和跨格规则约束内容区域；不同模块共享对齐线，比凭感觉摆放更易扩展。
- **典型场景：** 多面板 CFD 工具、项目管理界面、海报和作品集。
- **相近概念区别：** Column Grid 主要处理列；Modular Grid 同时有行与列。Bento Grid 是一种不等大小卡片组织方式，可建立在模块网格上；CSS Grid 是实现手段。
- **正例：** 示意：12列中结果画布跨8列，指标跨4列；各区从同一基线起排。
- **反例：** 每张卡片宽度、边距、高度随机写死，窗口改变时产生错位。
- **如何用于 AI 需求：** 画出共同对齐线。画布可以跨格，图例不能与画布分离。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 使用模块化网格：桌面 12 列，24px gutter，画布跨 8 列、指标跨 4 列；窄屏转单列，卡片边缘对齐。
- **English prompt:** Use a modular grid: 12 columns and 24px gutters on desktop, a canvas spanning 8 columns and metrics spanning 4; collapse to one column on narrow screens and align card edges.
- **限制与误区：** 网格不是必须画出的边框；不强制全部卡片等大；图像、可读文字可能需要跨格。
- **参考：** [R4](references.md#r4)

</details>

<a id="responsive-design"></a>

### 08 · Responsive Design｜响应式设计

- **类别与定义：** 前端设计与实现范式。根据视口与设备能力调整排版、尺寸和交互，使同一内容在不同环境可使用。
- **原理与特征：** 使用弹性尺寸、流式网格、断点、图片等比例缩放，以及按空间重排而非简单整体缩小。
- **典型场景：** 窗口化/全屏桌面工程工具、移动网页知识库、图像查看器。
- **相近概念区别：** Adaptive Design 常描述按预定设备档位切换布局；响应式强调流动性，实际方案可结合断点和自适应模式。
- **正例：** 大屏双栏，小屏画布在上、指标在下；图像 contain；专业二维图可单独缩放。
- **反例：** 将整个桌面面板等比缩到手机，文字和按钮小到无法阅读。
- **如何用于 AI 需求：** 要求查看同一次任务在多个窗口的截图，核对图像边界、单位和操作入口。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 实现响应式布局：≥1024px 双栏，<1024px 单列；图像保持比例不裁切，正文不低于 14px；测试 390、768、1440px；普通页面无横向溢出，二维图可独立缩放。
- **English prompt:** Implement responsive layout: two columns at 1024px and above, one below. Preserve image aspect ratio without cropping; body text at least 14px. Test widths of 390, 768 and 1440px, avoid page-level horizontal overflow, and allow independent zoom for 2D plots.
- **限制与误区：** 断点与字号是本例验收建议，不是通用行业标准。二维仿真图可能需要二维滚动；内容重排不能漏掉操作。
- **参考：** [R9](references.md#r9)、[R5](references.md#r5)

</details>

<img src="assets/comparison.png" width="500" alt="视觉图鉴，按编号比较五组界面选择">

## 第三步 · 决定删掉什么、折叠什么

重复标题可以删，排查故障需要的参数可以收起，影响结果判断的信息必须常驻。

<a id="minimalism"></a>

### 05 · Minimalism / Minimalist Design｜极简主义／极简设计

- **类别与定义：** 设计风格与信息策略。通过取舍保留任务必需内容、限制装饰和视觉噪声，强调清晰与秩序。
- **原理与特征：** 精简非必要层级、减少颜色与字体数量、提高重要内容占比；设计前区分必需信息与冗余。
- **典型场景：** 专业工程界面、单页工具、作品展示；也可用于复杂工作流的默认视图。
- **相近概念区别：** Flat Design 主要关乎视觉材质和立体感；Minimalism 是减少无关信息的策略，极简也可以有轻微阴影。
- **正例：** 只显示结果、主要操作、工况摘要；高级参数仍可通过入口访问。
- **反例：** 删除按钮文字、错误原因、单位等必要信息，仅留下含义不明图标。
- **如何用于 AI 需求：** 逐项询问删掉后会不会改变用户判断。删掉重复的“结果”标题，保留未收敛警告。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 采用功能导向的极简设计：去除装饰性标签与重复标题，保留数值、单位、错误状态和可访问操作；仅一个主强调色。
- **English prompt:** Use functional minimalism: remove decorative labels and repeated headings while retaining metrics, units, error states and accessible controls. Use one primary accent color.
- **限制与误区：** 没有统一的极简量化标准；少不必然好，高信息密度的专业任务应优先效率。
- **参考：** [R3](references.md#r3)、[R6](references.md#r6)

</details>

<a id="progressive-disclosure"></a>

### 09 · Progressive Disclosure｜渐进式披露

- **类别与定义：** 交互设计模式。默认展示主要功能和信息，需要时再揭示低频或高级细节。
- **原理与特征：** 按任务频率、复杂度和风险划分默认层与深层；用明确入口和状态摘要保证可发现性。
- **典型场景：** 高级仿真工况、模型超参、Agent 调试日志、专家模式。
- **相近概念区别：** Stepper 是把流程分步骤；渐进披露是按需要揭示复杂度，可以发生在同一步内。
- **正例：** 默认显示求解配置摘要和开始按钮；高级设置展开才可调迭代数与并行数。
- **反例：** 把取消、失败说明、运行进度也藏在折叠区域，重要信息无法及时发现。
- **如何用于 AI 需求：** 明列默认可见、按需展开和始终不可隐藏三类内容。折叠后仍要看得出配置被改过。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 采用渐进式披露：默认展示必需工况、运行状态和执行操作；高级设置在明确可展开区域，收起时显示已修改摘要，取消与错误信息始终可见。
- **English prompt:** Apply progressive disclosure: show essential conditions, status and execution by default. Put advanced settings in a clearly expandable region with a changed-values summary when collapsed. Keep cancel controls and errors visible.
- **限制与误区：** 应经常用任务测试验证哪些信息可隐藏；高风险设置需可发现、可撤销，不要用折叠掩盖警示。
- **参考：** [R10](references.md#r10)

</details>

## 第四步 · 把视觉要求写进组件规则

先让按钮像按钮，再确定哪些区域可以装饰。最后给重复使用的设计决策命名。

<a id="flat-design"></a>

### 06 · Flat Design｜扁平化设计

- **类别与定义：** 视觉风格。减少拟物、纹理、强高光和立体效果，更多使用纯色、清晰几何与文字。
- **原理与特征：** 弱化装饰材质；使用形状、填色、边界与状态反馈提示可交互性。面向任务时可使用轻微层级阴影（常被称为 Flat 2.0）。
- **典型场景：** 网页仪表盘、图标、表单、技术文档与轻量工具。
- **相近概念区别：** 拟物设计模仿现实对象材质；极简侧重信息取舍。扁平风可以包含大量信息。
- **正例：** 主按钮纯色矩形且有文字、悬停和焦点；次按钮有边框。
- **反例：** 纯色按钮与不可点击文本几乎相同，用户无法预期交互。
- **如何用于 AI 需求：** 分别指定按钮的默认、悬停和键盘焦点样式。不要让静态状态标签看起来也能点击。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 采用 Flat Design：纯色表面、简洁边界、无强拟物材质；按钮与静态文字必须可区分，提供 hover/focus/disabled 状态。
- **English prompt:** Use flat design: solid surfaces, clean boundaries and no heavy skeuomorphic textures. Distinguish actionable controls from static text; include hover, focus and disabled states.
- **限制与误区：** 扁平不意味着完全禁用阴影，也不能牺牲交互线索。
- **参考：** [R7](references.md#r7)

</details>

<a id="gradient"></a>

### 07 · Gradient｜渐变

- **类别与定义：** 视觉技法／CSS 图像类型。两种或更多颜色之间按空间位置连续变化，可由方向与颜色停靠点控制。
- **原理与特征：** 线性渐变沿方向改变颜色；径向渐变围绕中心变化。颜色过渡可产生氛围和视觉引导。
- **典型场景：** 产品封面、AI 应用品牌背景、按钮强调、颜色图例（需真实映射）。
- **相近概念区别：** 渐变是单个视觉元素的颜色过渡，不是整体风格。数据 colormap 必须与实际数值映射一致，不等于装饰渐变。
- **正例：** 背景从浅青到纸白，局部范围有限且文字对比充足。
- **反例：** 每一张卡都使用高饱和渐变；压力云图颜色未对应图例刻度。
- **如何用于 AI 需求：** 分别规定装饰区和数据区。图例的颜色、上下限和单位随原始数据保留。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 只在顶部主视觉使用 135° 的 #D8F3F0 到 #FFFFFF 线性渐变；内容区保持纯色，检查文字对比。数据图例使用真实数值映射而非装饰色。
- **English prompt:** Use a 135-degree linear gradient from #D8F3F0 to #FFFFFF only in the hero area. Keep content surfaces solid and verify text contrast. Map data colors to actual numeric values.
- **限制与误区：** 指定方向、颜色与使用范围；跨背景对比需逐处检查。视觉渐变不能替代压力/温度标量场的数值表达。
- **参考：** [R8](references.md#r8)

</details>

<a id="design-tokens"></a>

### 10 · Design Tokens｜设计令牌／设计变量

- **类别与定义：** 工程化设计方法。将可复用设计决策（如颜色、间距、圆角、字重）用命名值记录，便于跨组件和主题统一。
- **原理与特征：** 基础 token 记录原值，语义 token 表达用途，组件 token 可进一步限定场景；在代码与设计文件间复用，减少散落硬编码。
- **典型场景：** 前端主题、数据看板、桌面软件、深浅模式和品牌迭代。
- **相近概念区别：** CSS 自定义属性是 Web 实现机制；设计 token 是可跨平台共享的设计决策。DTCG 2025.10 是社区组报告，不是 W3C 正式标准。
- **正例：** 使用 color.text.primary、color.action.primary、space.md 等语义名称，组件引用而不直接写色值。
- **反例：** 每个组件硬编码近似蓝色、边距和圆角，主题升级难以统一。
- **如何用于 AI 需求：** 先按用途命名。警告和主操作即使今天同色，未来也可能独立变化。

<details>
<summary>双语指令、误区与来源</summary>

- **中文提示词：** 建立基础和语义 design tokens：color.text.primary、color.action.primary、space.sm/md/lg、radius.card；组件统一引用，提供浅色主题映射并检查对比度，不改变业务逻辑。
- **English prompt:** Define primitive and semantic design tokens: color.text.primary, color.action.primary, space.sm/md/lg and radius.card. Reuse them across components, provide a light-theme mapping, and validate contrast without changing business logic.
- **限制与误区：** 不要把所有一次性参数都 token 化；主题变更必须测试语义与可访问性。采用团队约定或经验证的工具交换格式。
- **参考：** [R11](references.md#r11)

</details>

<img src="assets/comparison-02.png" width="500" alt="视觉图鉴，按编号比较五组界面选择">

## 交付练习 · 给开发助手的需求

**原话** “结果页看起来太乱了，把图放大，其他都简化。”

这句话容易让实现者把状态和参数一起藏起来。下面的版本先限定数据含义，再给布局自由度，最后要求可检查的结果。

> 只修改仿真结果页前端。先检查接口里进程状态和收敛状态的来源，列出能直接使用的字段，缺少的字段标为未知。保留原始读数、有效位、工况、图例和后端逻辑。
>
> 将 Cd 与收敛状态并排，空间不足时紧邻换行。进程结束但未收敛时标注“未收敛 · 暂定值”。如果已有残差记录，提供查看入口。没有记录时明确提示，避免空按钮。仅折叠低频参数，错误始终可见。
>
> 宽屏采用画布与指标双栏，窄屏单列。图例和图一起移动，保持图像比例。提供 390、768、1440 px 三种宽度的截图，并分别验证已收敛、未收敛、状态缺失三种数据。列出未实际运行的检查。

### 怎么验收

| 输入 | 应看到 | 不能接受 |
|---|---|---|
| 进程结束，明确未收敛 | 数值与暂定状态同屏 | 只显示绿色“完成” |
| 收敛字段缺失 | 状态未知 | 默认成功或默认失败 |
| 记录不存在 | 无记录提示 | 点击后空白 |
| 390 px 窄窗口 | 图例随图移动，读数和操作可达 | 为塞进首屏而裁图 |

**迁移到模型评测。** 假设两次准确率都是 92%，一次跑完全部样本，一次只完成了 46/50 的正确预测且还有 950 个样本待处理。第二次应把“已处理 50/1000，暂定准确率 92%”放在一起。这里复用的是把读数与适用条件共同呈现的原则。

[做五道题](quiz.md) · [看知识海报和图鉴](assets/README.md) · [查原始资料](references.md) · [返回首页](../../../README.md)
