# Vol.001｜双语提示词集合

按实际项目替换示例尺寸和约束；不擅自更改后端或工程数据。每条都可单独使用。

## Visual Hierarchy｜视觉层级

中文：建立三级视觉层级：核心指标 32px/semibold，模块标题 18px，说明文字 14px；唯一主按钮用强调色，保留次级文本可读对比度。

English: Create three levels of visual hierarchy: 32px semibold key metric, 18px section headings, 14px supporting text. Reserve the accent color for the single primary action and preserve readable contrast.

## Negative Space / White Space｜负空间／留白

中文：使用有目的的留白：组内 8px、相关区块 16px、独立章节 32px；将空余空间优先让给结果画布，禁止为了留白而截断信息。

English: Use purposeful negative space: 8px within groups, 16px between related blocks, 32px between sections. Give remaining space to the result canvas; never hide information just to create whitespace.

## Modular Grid｜模块化网格

中文：使用模块化网格：桌面 12 列，24px gutter，画布跨 8 列、指标跨 4 列；窄屏转单列，卡片边缘对齐。

English: Use a modular grid: 12 columns and 24px gutters on desktop, a canvas spanning 8 columns and metrics spanning 4; collapse to one column on narrow screens and align card edges.

## Contrast｜对比

中文：正文及必要文本检查 WCAG 2.2 AA 对比度；常规文本至少 4.5:1，大文本至少 3:1（按规范定义与例外）；状态另用文字或图标，不只依靠颜色。

English: Check WCAG 2.2 AA text contrast: at least 4.5:1 for normal text and 3:1 for large text, subject to defined exceptions. Include text or icons for state, not color alone.

## Minimalism / Minimalist Design｜极简主义／极简设计

中文：采用功能导向的极简设计：去除装饰性标签与重复标题，保留数值、单位、错误状态和可访问操作；仅一个主强调色。

English: Use functional minimalism: remove decorative labels and repeated headings while retaining metrics, units, error states and accessible controls. Use one primary accent color.

## Flat Design｜扁平化设计

中文：采用 Flat Design：纯色表面、简洁边界、无强拟物材质；按钮与静态文字必须可区分，提供 hover/focus/disabled 状态。

English: Use flat design: solid surfaces, clean boundaries and no heavy skeuomorphic textures. Distinguish actionable controls from static text; include hover, focus and disabled states.

## Gradient｜渐变

中文：只在顶部主视觉使用 135° 的 #D8F3F0 到 #FFFFFF 线性渐变；内容区保持纯色，检查文字对比。数据图例使用真实数值映射而非装饰色。

English: Use a 135-degree linear gradient from #D8F3F0 to #FFFFFF only in the hero area. Keep content surfaces solid and verify text contrast. Map data colors to actual numeric values.

## Responsive Design｜响应式设计

中文：实现响应式布局：≥1024px 双栏，<1024px 单列；图像保持比例不裁切，正文不低于 14px；测试 390、768、1440px；普通页面无横向溢出，二维图可独立缩放。

English: Implement responsive layout: two columns at 1024px and above, one below. Preserve image aspect ratio without cropping; body text at least 14px. Test widths of 390, 768 and 1440px, avoid page-level horizontal overflow, and allow independent zoom for 2D plots.

## Progressive Disclosure｜渐进式披露

中文：采用渐进式披露：默认展示必需工况、运行状态和执行操作；高级设置在明确可展开区域，收起时显示已修改摘要，取消与错误信息始终可见。

English: Apply progressive disclosure: show essential conditions, status and execution by default. Put advanced settings in a clearly expandable region with a changed-values summary when collapsed. Keep cancel controls and errors visible.

## Design Tokens｜设计令牌／设计变量

中文：建立基础和语义 design tokens：color.text.primary、color.action.primary、space.sm/md/lg、radius.card；组件统一引用，提供浅色主题映射并检查对比度，不改变业务逻辑。

English: Define primitive and semantic design tokens: color.text.primary, color.action.primary, space.sm/md/lg and radius.card. Reuse them across components, provide a light-theme mapping, and validate contrast without changing business logic.

## 综合场景：工程仿真工作台

请对一个虚构的汽车空气动力学仿真工作台进行 UI 层面的重构，保留求解器、后端接口、结果数据和业务规则不变。
1. 视觉层级：将 Cd（示例 0.31，无真实仿真结论）、运行状态、主操作设为核心信息；图例、单位和工况可读，次要说明降低权重。
2. 使用 12 列 modular grid，桌面结果图跨 8 列、指标跨 4 列，24px gutter；合理利用 negative space，组内 8px、组间 24px。
3. 采用 functional minimalism 与 flat design：移除冗余标题，不隐藏必要信息；明确按钮 hover/focus/disabled。顶部可用浅青到白的局部 gradient，不改变 CFD 云图配色或映射。
4. 使用 semantic design tokens 管理文字色、主操作色、间距、圆角，检查 WCAG 2.2 AA 文本对比度及焦点、状态提示；状态不能只靠颜色。
5. 响应式：≥1024px 双栏，窄屏单列；保持图像比例、优化全屏/窗口化，不裁内容。测试 390、768、1440px。
6. 渐进式披露：默认显示必要工况、运行状态及主要操作；高级设置明确可展开、折叠态显示修改摘要，保留取消和错误详情。
7. 先检查现有代码、提供修改计划；再实现 UI 并报告改动文件、各视口截图与测试结果。未经确认不改后端。

English:

Refactor only the UI of a fictional aerodynamic simulation workbench; preserve the solver, backend APIs, actual result data and business rules. Prioritize drag coefficient (Cd, illustrative value 0.31), run status and the primary action; retain units and legends. Build a 12-column modular grid with an 8/4 split, 24px gutters and purposeful spacing. Use functional minimalism, flat design, clear control states and a restrained decorative gradient only in the header; leave scientific colormaps unchanged. Centralize semantic design tokens and validate WCAG 2.2 AA contrast and keyboard focus. Use a responsive two-column layout at 1024px and up, otherwise one column, with proportional images. Test 390/768/1440px. Apply progressive disclosure for advanced settings, keep cancellations and errors visible, and show changed settings in the collapsed summary. Review the existing code, propose changes, then implement only the UI and report modified files, viewport screenshots and test outcomes.

## 通用公式
任务对象 + 专业概念 + 具体作用范围 + 数值或行为规则 + 验收指标 + 不改动的边界。
