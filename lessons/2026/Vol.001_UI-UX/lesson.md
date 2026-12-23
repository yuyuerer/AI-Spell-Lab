# Vol.001｜UI/UX 与视觉设计
日期：2026-12-23（北京时间，初始化试运行） · 10 个术语 · 建议 40 分钟

## 导读
UI（User Interface）是人与软件交互的界面及可感知部件，UX（User Experience）是用户在完成任务过程中的整体体验。只说“做得好看、高级一点”难以让 AI 确定内容优先级、布局规则和交互边界；本期用设计原则、风格、交互模式及前端实现范式，将主观评价转化为可讨论、可测试的要求。适合软件开发、AI 工作流、工程工具、数据图表和科研报告。

### 学习简报
[知识海报 01](assets/poster.png) · [知识海报 02](assets/poster-02.png) · [视觉对比图鉴 01](assets/comparison.png) · [视觉对比图鉴 02](assets/comparison-02.png)

![知识海报第一部分](assets/poster.png)

## 1. 核心术语精讲

### 1. Visual Hierarchy｜视觉层级

- **类别与定义：** 设计原则。利用大小、字重、颜色、位置与分组引导视线，使首要信息先被识别。
- **原理与特征：** 先定义任务优先级，再给主信息更强的视觉信号；次级信息使用较弱但可读的样式。视觉焦点应和业务焦点一致。
- **典型场景：** 仪表盘 Cd 值、主行动按钮、模型生成结果、报告摘要。
- **相近概念区别：** 它管理注意力顺序，不等于信息架构（内容如何组织）；层级不是单纯把标题放大。
- **正例：** 将 Cd=0.31（示意数据）作为首要读数，单位、工况、压力云图次之。
- **反例：** 所有数值同字号、都使用亮色，导致无从判断关注重点。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 建立三级视觉层级：核心指标 32px/semibold，模块标题 18px，说明文字 14px；唯一主按钮用强调色，保留次级文本可读对比度。
- **English prompt:** Create three levels of visual hierarchy: 32px semibold key metric, 18px section headings, 14px supporting text. Reserve the accent color for the single primary action and preserve readable contrast.
- **限制与误区：** 数值仅是本例起点；密集工作台与移动场景应调整。不可把警告或必要标签当装饰隐藏。
- **参考：** [R1](references.md#r1)、[R2](references.md#r2)

### 2. Negative Space / White Space｜负空间／留白

- **类别与定义：** 设计原则。元素周围与之间有意保留的空间；不要求白色，是版面结构的一部分。
- **原理与特征：** 借助邻近关系将同类内容聚合、隔离无关区域并降低视觉噪声；控制组内小间距、组间大间距。
- **典型场景：** 表单、卡片、数据图例、报告图文编排。
- **相近概念区别：** Padding 是容器内边距、margin 是外部间距；留白是感知与构图目标，可由多种属性实现。
- **正例：** 图例内部 8px，图与图例 16px，独立模块 32px。
- **反例：** 只把间距全局乘二；结果视口留大片空白却挤压核心图像。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 使用有目的的留白：组内 8px、相关区块 16px、独立章节 32px；将空余空间优先让给结果画布，禁止为了留白而截断信息。
- **English prompt:** Use purposeful negative space: 8px within groups, 16px between related blocks, 32px between sections. Give remaining space to the result canvas; never hide information just to create whitespace.
- **限制与误区：** 留白与信息密度存在权衡；不等于删除数据，密集表格也能通过间距形成层级。
- **参考：** [R2](references.md#r2)、[R3](references.md#r3)

### 3. Modular Grid｜模块化网格

- **类别与定义：** 布局方法。由重复行、列和间隔构成的对齐体系，多个模块可跨格组合。
- **原理与特征：** 以列宽、行高、gutter、边距和跨格规则约束内容区域；不同模块共享对齐线，比凭感觉摆放更易扩展。
- **典型场景：** 多面板 CFD 工具、项目管理界面、海报和作品集。
- **相近概念区别：** Column Grid 主要处理列；Modular Grid 同时有行与列。Bento Grid 是一种不等大小卡片组织方式，可建立在模块网格上；CSS Grid 是实现手段。
- **正例：** 示意：12列中结果画布跨8列，指标跨4列；各区从同一基线起排。
- **反例：** 每张卡片宽度、边距、高度随机写死，窗口改变时产生错位。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 使用模块化网格：桌面 12 列，24px gutter，画布跨 8 列、指标跨 4 列；窄屏转单列，卡片边缘对齐。
- **English prompt:** Use a modular grid: 12 columns and 24px gutters on desktop, a canvas spanning 8 columns and metrics spanning 4; collapse to one column on narrow screens and align card edges.
- **限制与误区：** 网格不是必须画出的边框；不强制全部卡片等大；图像、可读文字可能需要跨格。
- **参考：** [R4](references.md#r4)

### 4. Contrast｜对比

- **类别与定义：** 设计原则／可访问性约束。通过色彩、亮度、尺寸、形状等差异区分元素；文本亮度对比度可量化。
- **原理与特征：** 视觉对比强调差异；可访问性对比以文字与背景相对亮度比衡量。WCAG 2.2 AA 正常文本通常至少 4.5:1，大文本至少 3:1，存在例外。
- **典型场景：** 小字号工况单位、图例、错误提示、按钮与背景、科研图的不同系列。
- **相近概念区别：** Visual Hierarchy 用对比建立阅读顺序；contrast 本身是差异。饱和度高不保证相对亮度差足够。
- **正例：** 深色文字配淡背景，状态同时用文字与图标；图例有可读数字。
- **反例：** 浅灰小字在白底上，红绿状态仅凭色彩区分。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 正文及必要文本检查 WCAG 2.2 AA 对比度；常规文本至少 4.5:1，大文本至少 3:1（按规范定义与例外）；状态另用文字或图标，不只依靠颜色。
- **English prompt:** Check WCAG 2.2 AA text contrast: at least 4.5:1 for normal text and 3:1 for large text, subject to defined exceptions. Include text or icons for state, not color alone.
- **限制与误区：** 达成单一比值不等于完整无障碍合规；组件边界、键盘导航、焦点和非文本对比另需检查。
- **参考：** [R2](references.md#r2)、[R5](references.md#r5)

### 5. Minimalism / Minimalist Design｜极简主义／极简设计

- **类别与定义：** 设计风格与信息策略。通过取舍保留任务必需内容、限制装饰和视觉噪声，强调清晰与秩序。
- **原理与特征：** 精简非必要层级、减少颜色与字体数量、提高重要内容占比；设计前区分必需信息与冗余。
- **典型场景：** 专业工程界面、单页工具、作品展示；也可用于复杂工作流的默认视图。
- **相近概念区别：** Flat Design 主要关乎视觉材质和立体感；Minimalism 是减少无关信息的策略，极简也可以有轻微阴影。
- **正例：** 只显示结果、主要操作、工况摘要；高级参数仍可通过入口访问。
- **反例：** 删除按钮文字、错误原因、单位等必要信息，仅留下含义不明图标。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 采用功能导向的极简设计：去除装饰性标签与重复标题，保留数值、单位、错误状态和可访问操作；仅一个主强调色。
- **English prompt:** Use functional minimalism: remove decorative labels and repeated headings while retaining metrics, units, error states and accessible controls. Use one primary accent color.
- **限制与误区：** 没有统一的极简量化标准；少不必然好，高信息密度的专业任务应优先效率。
- **参考：** [R3](references.md#r3)、[R6](references.md#r6)

### 6. Flat Design｜扁平化设计

- **类别与定义：** 视觉风格。减少拟物、纹理、强高光和立体效果，更多使用纯色、清晰几何与文字。
- **原理与特征：** 弱化装饰材质；使用形状、填色、边界与状态反馈提示可交互性。面向任务时可使用轻微层级阴影（常被称为 Flat 2.0）。
- **典型场景：** 网页仪表盘、图标、表单、技术文档与轻量工具。
- **相近概念区别：** 拟物设计模仿现实对象材质；极简侧重信息取舍。扁平风可以包含大量信息。
- **正例：** 主按钮纯色矩形且有文字、悬停和焦点；次按钮有边框。
- **反例：** 纯色按钮与不可点击文本几乎相同，用户无法预期交互。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 采用 Flat Design：纯色表面、简洁边界、无强拟物材质；按钮与静态文字必须可区分，提供 hover/focus/disabled 状态。
- **English prompt:** Use flat design: solid surfaces, clean boundaries and no heavy skeuomorphic textures. Distinguish actionable controls from static text; include hover, focus and disabled states.
- **限制与误区：** 扁平不意味着完全禁用阴影，也不能牺牲交互线索。
- **参考：** [R7](references.md#r7)

### 7. Gradient｜渐变

- **类别与定义：** 视觉技法／CSS 图像类型。两种或更多颜色之间按空间位置连续变化，可由方向与颜色停靠点控制。
- **原理与特征：** 线性渐变沿方向改变颜色；径向渐变围绕中心变化。颜色过渡可产生氛围和视觉引导。
- **典型场景：** 产品封面、AI 应用品牌背景、按钮强调、颜色图例（需真实映射）。
- **相近概念区别：** 渐变是单个视觉元素的颜色过渡，不是整体风格。数据 colormap 必须与实际数值映射一致，不等于装饰渐变。
- **正例：** 背景从浅青到纸白，局部范围有限且文字对比充足。
- **反例：** 每一张卡都使用高饱和渐变；压力云图颜色未对应图例刻度。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 只在顶部主视觉使用 135° 的 #D8F3F0 到 #FFFFFF 线性渐变；内容区保持纯色，检查文字对比。数据图例使用真实数值映射而非装饰色。
- **English prompt:** Use a 135-degree linear gradient from #D8F3F0 to #FFFFFF only in the hero area. Keep content surfaces solid and verify text contrast. Map data colors to actual numeric values.
- **限制与误区：** 指定方向、颜色与使用范围；跨背景对比需逐处检查。视觉渐变不能替代压力/温度标量场的数值表达。
- **参考：** [R8](references.md#r8)

### 8. Responsive Design｜响应式设计

- **类别与定义：** 前端设计与实现范式。根据视口与设备能力调整排版、尺寸和交互，使同一内容在不同环境可使用。
- **原理与特征：** 使用弹性尺寸、流式网格、断点、图片等比例缩放，以及按空间重排而非简单整体缩小。
- **典型场景：** 窗口化/全屏桌面工程工具、移动网页知识库、图像查看器。
- **相近概念区别：** Adaptive Design 常描述按预定设备档位切换布局；响应式强调流动性，实际方案可结合断点和自适应模式。
- **正例：** 大屏双栏，小屏画布在上、指标在下；图像 contain；专业二维图可单独缩放。
- **反例：** 将整个桌面面板等比缩到手机，文字和按钮小到无法阅读。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 实现响应式布局：≥1024px 双栏，<1024px 单列；图像保持比例不裁切，正文不低于 14px；测试 390、768、1440px；普通页面无横向溢出，二维图可独立缩放。
- **English prompt:** Implement responsive layout: two columns at 1024px and above, one below. Preserve image aspect ratio without cropping; body text at least 14px. Test widths of 390, 768 and 1440px, avoid page-level horizontal overflow, and allow independent zoom for 2D plots.
- **限制与误区：** 断点与字号是本例验收建议，不是通用行业标准。二维仿真图可能需要二维滚动；内容重排不能漏掉操作。
- **参考：** [R9](references.md#r9)、[R5](references.md#r5)

### 9. Progressive Disclosure｜渐进式披露

- **类别与定义：** 交互设计模式。默认展示主要功能和信息，需要时再揭示低频或高级细节。
- **原理与特征：** 按任务频率、复杂度和风险划分默认层与深层；用明确入口和状态摘要保证可发现性。
- **典型场景：** 高级仿真工况、模型超参、Agent 调试日志、专家模式。
- **相近概念区别：** Stepper 是把流程分步骤；渐进披露是按需要揭示复杂度，可以发生在同一步内。
- **正例：** 默认显示求解配置摘要和开始按钮；高级设置展开才可调迭代数与并行数。
- **反例：** 把取消、失败说明、运行进度也藏在折叠区域，重要信息无法及时发现。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 采用渐进式披露：默认展示必需工况、运行状态和执行操作；高级设置在明确可展开区域，收起时显示已修改摘要，取消与错误信息始终可见。
- **English prompt:** Apply progressive disclosure: show essential conditions, status and execution by default. Put advanced settings in a clearly expandable region with a changed-values summary when collapsed. Keep cancel controls and errors visible.
- **限制与误区：** 应经常用任务测试验证哪些信息可隐藏；高风险设置需可发现、可撤销，不要用折叠掩盖警示。
- **参考：** [R10](references.md#r10)

### 10. Design Tokens｜设计令牌／设计变量

- **类别与定义：** 工程化设计方法。将可复用设计决策（如颜色、间距、圆角、字重）用命名值记录，便于跨组件和主题统一。
- **原理与特征：** 基础 token 记录原值，语义 token 表达用途，组件 token 可进一步限定场景；在代码与设计文件间复用，减少散落硬编码。
- **典型场景：** 前端主题、数据看板、桌面软件、深浅模式和品牌迭代。
- **相近概念区别：** CSS 自定义属性是 Web 实现机制；设计 token 是可跨平台共享的设计决策。DTCG 2025.10 是社区组报告，不是 W3C 正式标准。
- **正例：** 使用 color.text.primary、color.action.primary、space.md 等语义名称，组件引用而不直接写色值。
- **反例：** 每个组件硬编码近似蓝色、边距和圆角，主题升级难以统一。
- **如何用于 AI 需求：** 说明对象、范围、可检查参数与保留条件，例如下面的可执行描述。
- **中文提示词：** 建立基础和语义 design tokens：color.text.primary、color.action.primary、space.sm/md/lg、radius.card；组件统一引用，提供浅色主题映射并检查对比度，不改变业务逻辑。
- **English prompt:** Define primitive and semantic design tokens: color.text.primary, color.action.primary, space.sm/md/lg and radius.card. Reuse them across components, provide a light-theme mapping, and validate contrast without changing business logic.
- **限制与误区：** 不要把所有一次性参数都 token 化；主题变更必须测试语义与可访问性。采用团队约定或经验证的工具交换格式。
- **参考：** [R11](references.md#r11)

![视觉对比图鉴上篇](assets/comparison.png)

![视觉对比图鉴下篇](assets/comparison-02.png)

## 2. 综合应用：工程仿真结果工作台

**普通描述：** “帮我优化这个界面，把它变得高级一点，结果图大一点，设置页简单一点。”

**专业需求描述：**

请对一个虚构的汽车空气动力学仿真工作台进行 UI 层面的重构，保留求解器、后端接口、结果数据和业务规则不变。
1. 视觉层级：将 Cd（示例 0.31，无真实仿真结论）、运行状态、主操作设为核心信息；图例、单位和工况可读，次要说明降低权重。
2. 使用 12 列 modular grid，桌面结果图跨 8 列、指标跨 4 列，24px gutter；合理利用 negative space，组内 8px、组间 24px。
3. 采用 functional minimalism 与 flat design：移除冗余标题，不隐藏必要信息；明确按钮 hover/focus/disabled。顶部可用浅青到白的局部 gradient，不改变 CFD 云图配色或映射。
4. 使用 semantic design tokens 管理文字色、主操作色、间距、圆角，检查 WCAG 2.2 AA 文本对比度及焦点、状态提示；状态不能只靠颜色。
5. 响应式：≥1024px 双栏，窄屏单列；保持图像比例、优化全屏/窗口化，不裁内容。测试 390、768、1440px。
6. 渐进式披露：默认显示必要工况、运行状态及主要操作；高级设置明确可展开、折叠态显示修改摘要，保留取消和错误详情。
7. 先检查现有代码、提供修改计划；再实现 UI 并报告改动文件、各视口截图与测试结果。未经确认不改后端。

**为什么更好？** 层级定位主要信息，留白和网格规定空间分配，极简/扁平/渐变描述视觉风格而不改变数据，响应式和渐进式披露规定行为，token 使设计可维护。用不同视口、对比度、可见性和后端不变作为验收，而非只依赖主观审美。

## 3. 速查表
| English | 中文 | 一句话抓住含义 |
|---|---|---|
| Visual Hierarchy | 视觉层级 | 利用大小、字重、颜色、位置与分组引导视线，使首要信息先被识别。 |
| Negative Space / White Space | 负空间／留白 | 元素周围与之间有意保留的空间 |
| Modular Grid | 模块化网格 | 由重复行、列和间隔构成的对齐体系，多个模块可跨格组合。 |
| Contrast | 对比 | 通过色彩、亮度、尺寸、形状等差异区分元素 |
| Minimalism / Minimalist Design | 极简主义／极简设计 | 通过取舍保留任务必需内容、限制装饰和视觉噪声，强调清晰与秩序。 |
| Flat Design | 扁平化设计 | 减少拟物、纹理、强高光和立体效果，更多使用纯色、清晰几何与文字。 |
| Gradient | 渐变 | 两种或更多颜色之间按空间位置连续变化，可由方向与颜色停靠点控制。 |
| Responsive Design | 响应式设计 | 根据视口与设备能力调整排版、尺寸和交互，使同一内容在不同环境可使用。 |
| Progressive Disclosure | 渐进式披露 | 默认展示主要功能和信息，需要时再揭示低频或高级细节。 |
| Design Tokens | 设计令牌／设计变量 | 将可复用设计决策（如颜色、间距、圆角、字重）用命名值记录，便于跨组件和主题统一。 |

## 4. 复习和资料
[5 道理解应用题与答案](quiz.md) · [完整双语提示词集合](prompts.md) · [参考资料及原始链接](references.md)

建议练习：任选一个现有界面，将“高级、好看、简单”改写为包含至少 4 个术语、明确边界和验收方式的指令。用自己的实际场景测试，但请勿在公开仓库提交内部资料。

![知识海报第二部分](assets/poster-02.png)
