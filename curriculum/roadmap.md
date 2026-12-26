# 从一句需求到一份能验收的成果

[回到首页](../README.md) · [学第一期](../lessons/2026/Vol.001_UI-UX/lesson.md) · [查术语](../glossary/index.md)

这是一份选题菜单。只有收到明确请求才发布一期。下面的顺序方便循序学习，编号表示路线位置，不预占期号。

## 从手头的任务出发

- **正在改软件** → A 的界面诊断 → B 的代码改动 → C 的服务集成。
- **准备实验或组会** → D 的评测 → F 的实验设计、可视化和论文表达。
- **正在做汽车造型** → E 的镜头、几何与材质 → F 的仿真比较。
- **想搭建智能体** → C 的接口契约与异步任务 → D 的工具、编排和评测。

每个方向用四个问题组织。括号里是选词样例，正式出课时扩展到 8–12 个，先查索引排除重复。

## A · 把审美要求说清楚
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| [如何改一张难读的结果页？](../lessons/2026/Vol.001_UI-UX/lesson.md) | Visual Hierarchy、Negative Space | 给出能用截图核对的改版要求 |
| 如何从历史任务继续编辑？ | Master–Detail、Stepper、Breadcrumbs | 画出新建、返回、分叉三条路径 |
| 怎样描述一种视觉风格？ | Swiss Style、Editorial Design、Color Palette | 用同一份数据制作两版报告，解释取舍 |
| 哪些变化需要动画？ | Easing、Transition、Reduced Motion | 为加载、完成、失败写动效及降级说明 |

## B · 让 AI 安全地改代码
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| 怎么限定改动范围？ | Acceptance Criteria、Non-goals、Regression | 给旧项目写一张可复现的问题单 |
| 怎么选择前端实现？ | CSR、SSR、Hydration | 比较内部工作台和公开知识站的技术需求 |
| 多页面如何同步状态？ | Single Source of Truth、Derived State | 消除切页后显示旧结果的问题 |
| 怎样证明修改有效？ | Fixture、Integration Test、Rollback | 写出回归用例与回退步骤 |

## C · 把模型接入软件
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| 图像上传后返回什么？ | Schema、Multipart、API Contract | 设计一份含失败响应的接口样例 |
| 长任务如何取消和重试？ | Job Queue、Idempotency、Timeout | 画出重复点击时的状态变化 |
| 如何交付可安装的软件？ | Runtime、Dependency Pinning、Packaging | 制作干净环境安装检查表 |
| 怎样定位一次失败？ | Trace ID、Structured Logging、Observability | 串联前端、推理服务和求解日志 |

## D · 让智能体的行为可检查
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| 如何给模型提供正确资料？ | Context Window、Retrieval、Reranking | 设计带出处的论文问答 |
| 如何选择工具和技能？ | Tool Calling、MCP、Skills | 为网格转换写输入、输出和缺参处理 |
| 何时需要多个智能体？ | Orchestration、Routing、Human-in-the-loop | 对照单流程和多代理的成本与失败点 |
| 如何判断流程可靠？ | Harness、Eval、Task Success Rate | 用五个失败样例检查停止条件 |

## E · 描述图像、三维与产品
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| 怎样拍出一致的视角？ | Focal Length、Projection、Extrinsics | 写一份汽车多视角拍摄清单 |
| 如何只改车尾？ | Inpainting、Mask、Conditioning | 明确允许编辑区域及保持项 |
| 网格可以交付了吗？ | SDF、Watertight Mesh、Manifold | 为生成模型列出几何验收项 |
| 如何描述产品质感？ | CMF、PBR、Roughness | 固定光照对比两种车漆方案 |

## F · 从工程结果到研究结论
| 任务 | 可学习的概念 | 交付练习 |
|---|---|---|
| 两次仿真能否直接比较？ | Boundary Condition、Residual、Mesh Independence | 标出缺失工况和限制 |
| 模型提升来自哪一步？ | Baseline、Ablation、Data Leakage | 设计控制变量的实验矩阵 |
| 图表会误导读者吗？ | Colormap、Normalization、Confidence Interval | 统一两张结果图的色标并解释不确定性 |
| 如何写出可复核的结论？ | Effect Size、External Validity、Reproducibility | 把实验日志整理成一张证据表和一段论文文字 |

## 怎么判断学会了

每期从一句真实但已脱敏的需求开始。先写自己的版本，再看正反例，最后换到陌生场景重写。能回答“改哪里、哪些必须保留、如何判断成功”才算完成。每学完一个方向，可把四次练习拼成一份交付说明。后续可以按需求加入其他领域，如声音设计、教育或技术翻译。
