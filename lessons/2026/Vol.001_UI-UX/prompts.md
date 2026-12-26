# Vol.001 · 给 AI 的改版指令

[回到课程](lesson.md)

## 完整案例 · 复制后替换页面与字段

只修改仿真结果页前端。先检查接口里进程状态和收敛状态的来源，列出能直接使用的字段，缺少的字段标为未知。保留原始读数、有效位、工况、图例和后端逻辑。

将 Cd 与收敛状态并排，空间不足时紧邻换行。进程结束但未收敛时标注“未收敛 · 暂定值”。如果已有残差记录，提供查看入口。没有记录时明确提示，避免空按钮。仅折叠低频参数，错误始终可见。

宽屏采用画布与指标双栏，窄屏单列。图例和图一起移动，保持图像比例。提供 390、768、1440 px 三种宽度的截图，并分别验证已收敛、未收敛、状态缺失三种数据。列出未实际运行的检查。

**English**

Refactor only the simulation results UI. Preserve raw values, precision, conditions, legends and solver behavior. Separate process completion from convergence. Show Cd beside the convergence status. Mark unconverged readings as provisional and missing status as unknown. Link residuals only when available. Keep errors visible and collapse infrequent parameters. Stack panels on narrow screens, preserving plot geometry and legends. Check converged, unconverged and missing states at 390, 768 and 1440 px. Report untested cases.

## 按需选用单项指令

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

