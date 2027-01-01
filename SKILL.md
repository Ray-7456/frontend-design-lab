---
name: frontend-design-lab
description: >-
  Frontend Design Lab（前端设计实验室）: 507 curated frontend design resources in 13 categories.
  Translates vague requests like 'make it look better' into professional terminology + concrete parameters, routes by scenario (landing page, dashboard, AI interface, animation, typography, component library, agent video production / product launch video), generates executable prompts, and audits designs to remove the generic AI look.
  Use when building or restyling frontend pages, landing pages, dashboards, admin panels, AI chat interfaces, UI components, animations, typography, or color schemes; when choosing UI components / component libraries / design systems / design tokens; for generative UI, micro-interactions, transitions, 3D or data visualization; when the user asks what an effect is called, wants a design prompt for an agent, or says a page looks too templated / AI-generated and wants a redesign audit.
  Also use Build Me mode when the user has no frontend experience, describes needs in plain language, or says "build me" / "帮我做个" / "不懂前端": interview in plain language first, translate into a professional spec, confirm, then route.
  前端设计实验室：整合 507 条前端设计资源（13 大类），把模糊的「好看一点」翻译成专业术语+具体参数，按场景路由选型（落地页/后台系统/AI 界面/动效/排版/组件库/Agent视频制作等），生成可直接执行的提示词，并按检查清单审查去 AI 味。
  当用户要做或改前端页面、落地页、仪表盘、后台、AI 聊天界面、组件、动效、排版、配色，问某个效果叫什么、要给 Agent 的设计提示词，或嫌页面太模板/有 AI 味要审查改进时使用。
  用户没前端经验、说大白话，或主动说 Build Me / 帮我做个 / 不懂前端时，进入 Build Me 模式：先大白话访谈，翻译成专业规格确认后再路由。
---

# Frontend Design Lab

核心思路：效果都有名字。先报术语、再给参数、最后验收——不要凭感觉描述「高级一点、丝滑一点」。

## 触发条件 When to Use

- 用户要做/改前端页面、落地页、仪表盘、后台系统、组件、AI 界面
- 用户问某个效果叫什么，或问动效/排版/配色术语
- 用户要一段发给 Agent（Codex/Claude Code/Cursor 等）的设计提示词
- 用户嫌页面有 AI 味、太模板、不好看，要审查改进
- 用户在选组件库/动效库/设计系统，纠结用哪个
- 用户要做产品宣传视频/发布片/讲解视频/口播剪辑/字幕配音（Agent视频制作）
- **Build Me 模式**：用户没前端经验、说大白话（「想做个卖蛋糕的页面，看着高级点」），或主动说 Build Me / 帮我做个 / 不懂前端 → 先读 [references/build-me.md](references/build-me.md) 用大白话访谈，把需求翻译成专业规格、经用户确认后再走下方路由；用户说关掉或需求已明确时退出该模式，不一直开启

## 场景路由决策表 Scenario Routing（先路由，再选型）

不要在 507 条里大海捞针。先判断场景，缩小到 2–3 个分类，再按首选资源选型，并向用户说明为什么选它。

| 场景 | 先看分类 | 首选资源 | 为什么 |
|---|---|---|---|
| 没前端经验 / 说大白话 / Build Me / 帮我做个 / 不懂前端 | 先访谈，后路由 | [references/build-me.md](references/build-me.md) | 用户说不出术语时先大白话访谈（给谁看、想让人做什么、喜欢什么感觉），翻译成专业规格确认单，用户确认后再按下方场景路由选型 |
| 落地页 Landing Page / 营销页 Marketing | 灵感案例、动效库与词典、UI组件库 | Refero、Mobbin 看真实产品；Magic UI / Aceternity / React Bits 点名炫酷组件；Motion 做入场动效 | 落地页拼第一印象与转化，真实产品参考防模板感，动效组件现成可用 |
| 后台 Admin / 仪表盘 Dashboard / SaaS | UI组件库、设计规范 | shadcn/ui + Radix（React）；Ant Design（中文企业级）；Mantine（开箱全家桶） | 后台拼效率与一致性，成熟组件库地基稳、无障碍齐全，别手写弹窗下拉 |
| AI 聊天 AI Chat / 生成式 UI Generative UI | AI界面组件、Agent Skill与DESIGN.md | assistant-ui / AI Elements（聊天 UI）；A2UI / json-render / OpenUI（生成式 UI 协议）；CopilotKit（应用内助手） | AI 界面有流式、工具调用、生成组件等专用问题，通用组件库解决不了 |
| 加动效 Animation / 微交互 Micro-interactions | 动效库与词典、交互式教程 | Motion（React 布局/手势动画）；GSAP（时间线/滚动叙事）；transitions.dev / Easings.net 查转场与缓动；animations.dev 学原则 | 先分清是状态反馈、入场、还是滚动叙事，三种动效工具完全不同 |
| 排版 Typography / 字体 Fonts / 阅读体验 Readability | 交互式教程、素材与字体、设计原理 | Cuvii《字体排版》；Practical Typography 原则；得意黑/永乐字体等中文字体 | 排版问题大多是行宽、行高、字距、层级，不是换字体能解决的 |
| 配色 Color / 主题 Theming / 深浅模式 Dark Mode | 设计原理、设计规范、设计工具 | oklch 色阶工具；Apple HIG / Material 3 规范；Tailwind v4 主题变量 | 用色阶系统和语义命名，不要裸色值乱飞；双主题必须查对比度 |
| 组件库选型 Component Library Selection | UI组件库、中文案例与跟踪名单 | React：shadcn/ui（可改源码）/ Mantine（全家桶）/ Chakra；Vue：Naive UI / Element Plus；语义 class 路线：daisyUI | 按框架、定制深度、团队语言选；选完说明取舍，不要只报名字 |
| 设计系统 Design System / Token Design Tokens | 设计规范、Agent Skill与DESIGN.md | Style Dictionary（token 流水线）；google-labs design.md（格式规范）；awesome-design-md（品牌风格参考） | 一处定义、多端同步；DESIGN.md 让 Agent 直接读懂品牌风格 |
| 3D / 数据可视化 Data Visualization / 图谱 Graph | 3D与可视化 | react-three-fiber + drei（React 写 Three.js）；Paper Shaders（着色器背景）；力导向/星系图谱自研 Canvas | 3D 拼性能与纵深，参数可调；图谱先分清 2D 力导向还是 3D 星系 |
| 去 AI 味 De-AI-fy / 改版审查 Redesign Audit | 设计原理、Agent Skill与DESIGN.md、灵感案例 | hallmark（AI 味体检）；Refactoring UI 原则；Refero 真实产品对照 | 先诊断模板感来源（紫蓝渐变、等权卡片墙、居中大标题），再逐项改 |
| 图标 Icons / 素材 Assets / 字体资源 Fonts | 素材与字体 | Lucide（图标事实标准）；中文字体看得意黑、永乐字体 | 图标统一描边与尺寸体系，别混用多套风格 |
| 做产品宣传视频 Product Launch Video / 发布片 / 讲解视频 Explainer / 口播剪辑 Talking-head Editing | Agent视频制作 | HyperFrames / Remotion（代码化视频框架）；video-shotcraft / huashu-motion / product-launch-motion（宣传片skill）；video-use / auto-editor（口播粗剪）；WhisperX（词级字幕）；CosyVoice（中文配音） | 先定片型（宣传/讲解/口播）再选流水线：代码化框架可复现可改一帧，字幕配音用词级时间戳对齐，先出脚本分镜确认再渲染 |
| 中文产品 Chinese Products / 国内案例 Local Cases | 中文案例与跟踪名单、UI组件库 | Ant Design / Naive UI；COCO 动廊；XboxYan 纯 CSS 动效；大厂设计系统复盘 | 中文排版与国内用户习惯和英文站不同，优先看本土案例 |

路由后仍拿不准时：查 `data/resources.json`（507 条，按 category/tags 检索），或看 [references/resources-map.md](references/resources-map.md) 每类精选代表作。

## 工作流 Workflow

### 1. 先定方向，别套模板
- 一句话定气质（给谁看、什么场景、什么情绪），亮点只花在一处，其余克制。
- 避开 AI 默认审美：紫蓝渐变堆砌、等权卡片墙、emoji 当图标、无层级的居中大标题。做换名测试：把产品名换掉还成立，就是模板，重做。

### 2. 按路由表查资源选型
- 全量数据：`data/resources.json`（507 条，13 大类）。字段：id、name、url、category、tags、why_good、interactive、terms、update_source、license、verified_at、source。
- 精选地图：[references/resources-map.md](references/resources-map.md)。
- 选型原则：地基用成熟库，炫酷效果点名组件，AI 界面用专用件，灵感先看真实产品再看获奖站。选完必须说明为什么。

### 3. 用术语+参数生成提示词
- 术语词典：[references/terms.md](references/terms.md)（中英文+通俗解释+给 Agent 的说法）。
- 模板：[references/prompt-templates.md](references/prompt-templates.md)（新页面/改版去噪/加动效/配色/排版）。
- 每条指令都要带数字：字号阶梯、间距倍数、对比度、动效时长与缓动曲线。没有参数的形容词删掉。

### 4. 落地必须用视觉参照，不许凭感觉发挥
文字规范只说「不要模板」，不说「好长什么样」——这是 skill 一次成型质感差的根源。动手前必读并实际使用：
- [references/design-tokens.md](references/design-tokens.md)：可直接复制的语义 tokens（oklch色阶、深浅双主题、字号阶梯1.25、间距4/8、同心圆角、分层阴影、动效时长缓动），整段贴入再换品牌强调色一处。
- [references/scene-recipes.md](references/scene-recipes.md)：落地页/仪表盘/新闻热点信息流/AI聊天/组件库展示五场景配方（布局结构、层级、关键组件、交互反馈、AI模板脸反例与改法），按场景对号入座。
- [references/visual-reference.md](references/visual-reference.md)：以实验室网站为质量标杆（苹果风结构、毛玻璃控制条、3D星系、瓷砖/舞台/Sheet）及「好看」判断标准，截图盲审逐项问。

### 5. 强制迭代验收回路（不许一次成型交付）
实验室网站的质感来自多轮审计迭代，skill 必须复刻这套方法：
1. **截图盲审**：做完必须真实浏览器截图（桌面+移动390px+深浅双主题各至少一张），只看图挑刺，不看代码自我感动；按 visual-reference 判断标准逐项问。
2. **至少两轮修改**：盲审发现的问题改完再截图复审，第二轮仍有层级/对比度/溢出问题继续改，不许首版直接交付。
3. **逐控件验反馈**：枚举每个按钮/筛选/滑杆/下拉/弹出层逐个操作；演示区至少两处肉眼可见变化（高亮放大且其余变淡、内容切换、大数字/图形变化、进度变化），带过渡；只改一行说明小字或回显选项名=无反馈，判弱反馈必须修。滑杆验极值，弹出层验点外/Esc关闭与开闭动画。
4. **同类问题全站排查**：发现一处（如下拉窗黑压黑），全站同类表面一起查一起修。
5. **诚实汇报检查范围**：实际查了多少、弱反馈几条、哪些只抽查/未覆盖，明说；不许把抽查说成穷举，不许把覆盖率数字说成反馈强。

### 6. 按清单审查
- [references/checklist.md](references/checklist.md)：层级、间距、排版、配色、动效、无障碍、状态齐全（空/加载/报错）。

## 避免再犯清单（用户实测抓到过，逐条必查）
- 换风格必须同时改布局结构和交互操作，只换配色不接受。
- 每条资源/模块必须专属交互，禁止不同模块共用同一分类模板只换标题文案；覆盖率100%不等于专属，须抽查同分类相邻两条演示确实不同。
- 点击交互必须有明显反馈（见迭代回路第3条），弱反馈判定剔除说明小字与标签回显再量演示区变化。
- 深浅双主题对比度：下拉窗/弹出层与背景拉开层级，不黑压黑/白压白；弹出层不透明、不穿透重叠、开闭有动画不瞬间消失。
- 滑杆拖动演示有可见变化；提示词随参数实时变，离开返回重置默认，有「恢复默认」。
- 导航/筛选/分段选中态与实际状态一致；计数口径统一由数据实时算不写死，各表面（页面/数据/skill/README/导出/GitHub）条数一致，未同步要在汇报明说。
- 术语真专业（Whitespace/Type Scale/Easing/Hero/CTA/Micro-interactions/Line-height/Measure/Contrast），不用半专业说法；大白话解释可以通俗，专业词必须经得起核对。
- 3D图谱真立体星系（纵深/视差/透视），不要平面旋转冒充；搜索索引场景词全量覆盖（小白会打的词也要能搜到）。
- 不做博客论坛长页，首屏有可操作入口；不加多余标签小字；保持结构手感。

## 硬规则 Hard Rules（默认值）

- 排版：正文 15–16px、行高 1.5–1.7、中文行宽约 40 字；大标题字距 -0.03em，小标签 0.09em；字号阶梯 ratio 1.25。
- 间距：4/8 倍数；亲密性分组，组内 4–6px、组间 24px，内紧外松，少用分隔线。
- 配色：60-30-10；正文对比度 ≥4.5:1；优先 oklch() 建色阶；语义命名（成功色）不用裸色值乱飞；深浅双主题都要查对比度，不黑压黑/白压白。
- 动效：UI 动画 <300ms；入场 ease-out、退场 ease-in；高频操作不动画；只动 transform/opacity；尊重 prefers-reduced-motion；弹出层打开/关闭要有动画，不瞬间消失。
- 交互：滑杆/参数调整必须有可见变化；选中态与实际状态一致；计数由数据实时计算不写死。
- 精致感：同心圆角（内=外-间距）、光学对齐、等宽数字、按下 scale 0.96–0.97、分层阴影统一光源。
- 无障碍：触控目标 ≥44px、焦点可见、键盘可达、弹窗焦点锁定与 Esc 关闭（用 Radix/Base UI 原语，别手写）。

## 版权与引用

- 本 skill 只提炼原则与术语并标注出处，不搬运付费内容（Refactoring UI、animations.dev、Devouring Details 等）。
- 引用资源时给出名称与链接；license 字段见 data/resources.json。
