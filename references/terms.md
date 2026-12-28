# 术语词典

格式：英文术语 / 中文名 — 通俗解释。「给 Agent 的说法」可直接复制，带参数。

## 动效词典（代码余生 8 个）
- **Gooey Effect / 液态融合** — 两个圆靠近时像液体拉丝粘连再分开。「加号点击后两边冒出按钮，分离时用 Gooey 液态融合拉丝（SVG goo filter）」
- **Particle Dissolve / 粒子消散** — 元素碎成粒子飘散。「删除卡片用 Particle Dissolve 粒子消散退场」
- **Pill Morph / 灵动岛变形** — 胶囊平滑变形展开。「通知用 Pill Morph 胶囊变形展开，不要生硬弹窗」
- **3D Accordion / 空间折叠** — 手风琴式三维折叠。「列表展开用 3D Accordion，带透视」
- **Border Beam / 流光边框** — 一道光沿边框跑圈。「重点卡片加 Border Beam，2–3 秒一圈，只用一处」
- **Squash & Stretch / 果冻回弹** — 压扁再弹回来。「图标点击 scale 先 0.9 后 1.05 再回 1，果冻回弹」
- **Card Stack Swipe / 卡片堆叠滑动** — 滑走一张露下一张。「选择界面用 Card Stack Swipe」
- **Circular Reveal / 径向主题切换** — 从点击处扩散圆切换主题。「深浅色切换用 Circular Reveal 从按钮处扩散」

## 动效通用
- **Easing / 缓动** — 动画的油门踩法。「入场 easeOutExpo cubic-bezier(0.16,1,0.3,1)，退场 ease-in，时长 <300ms」
- **Spring / 弹簧动效** — 有回弹的物理运动。「spring stiffness≈300、damping≈30」
- **Stagger / 错峰入场** — 一排元素依次晚一点点动。「列表 stagger 40ms 依次入场」
- **Micro-interaction / 微交互** — 点击切换的小反馈。「按下 scale 0.97，状态切换 150–250ms」
- **View Transition / 视图过渡** — 页面切换元素平滑变形过去。「转场用 View Transitions 共享元素，不要整页闪烁」
- **Scroll-driven Animation / 滚动驱动动画** — 滚到哪播到哪。「用 animation-timeline: scroll()，带 @supports 降级」
- **Streaming Text / 流式文本** — AI 回复逐字蹦出。「流式输出配思考态 shimmer，处理 submitted/streaming/ready/error」

## 排版
- **Typography / 字体排版** — 文字怎么排决定先看什么。「先建字号阶梯再写页面」
- **Type Scale / 字号阶梯** — 字号按比例排队。「base 16px、ratio 1.25 生成字阶」
- **Line Height / 行高** — 每行占多高。「正文 1.5–1.7，标题 1.1–1.25」
- **Tracking / 字距** — 字母间空隙。「大标题 -0.03em，全大写小标签 0.09em」
- **Kerning / 字偶距** — 特定字母对单独调距。「大标题检查 AW/VA 等字母对间距」
- **Measure / 行宽** — 一行多少字。「中文约 40 字（40ic），英文 45–65ch」
- **Proximity / 亲密性** — 相关的靠紧、无关的离远。「组内 4–6px、组间 24px，不用分隔线分组」
- **Vertical Rhythm / 垂直韵律** — 间距像节拍对齐。「间距全用 4/8 倍数」
- **Tabular Numerals / 等宽数字** — 数字等宽不抖。「数字场景 font-variant-numeric: tabular-nums」
- **Kinsoku / 标点禁则** — 标点不能落行首。「中文遵守禁则，中英文间留约 1/4 字空隙」
- **Fluid Typography / 流式排版** — 字号随屏宽滑梯变化。「clamp() 流式字阶，输出 CSS 变量」

## 配色
- **Hue/Saturation/Lightness / 色相饱和度明度** — 颜色的三个旋钮。「报 HSL/OKLCH 数值，不要只说蓝色」
- **OKLCH** — 感知均匀的现代色彩空间。「用 oklch() 建色阶与暗色主题」
- **Contrast Ratio / 对比度** — 文字背景差多少。「正文 ≥4.5:1，大标题 ≥3:1」
- **60-30-10 Rule** — 背景六成辅助三成强调一成。「按 60-30-10 分配并导出 CSS 变量」
- **Design Tokens / 设计令牌** — 颜色间距圆角的统一字典。「先定义 tokens 再生成组件，禁止硬编码色值」
- **Semantic Tokens / 语义令牌** — 按用途命名。「颜色叫 success-icon 不叫 green-500」

## 层级与布局
- **Visual Hierarchy / 信息层级** — 先看到最重要的。「关键信息大字号，次要弱化，去噪」
- **De-emphasize / 弱化次要** — 别放大重点，把周围调淡。「次要信息降对比度与字重」
- **Whitespace / 留白** — 空着也是设计。「用留白代替分隔线」
- **Elevation / 层高** — 物体离桌面多高，阴影表达。「分层阴影+统一光源做三档 elevation」
- **Concentric Border Radius / 同心圆角** — 内外圆角同心。「内圆角=外圆角-间距」
- **Optical Alignment / 光学对齐** — 看起来齐比量起来齐重要。「图标与文字按视觉重心微调 1–2px」
- **Empty State / 空状态** — 没数据时长什么样。「补齐空/加载/报错状态再交付」
- **Headless UI / 无头组件** — 只给行为骨架不给外观。「弹窗用 Radix 处理焦点锁定/Esc/ARIA」
- **Swap Test / 换名测试** — 换掉产品名还成立就是模板。「交付前做换名测试，成立则重做方向」

## 查新新增术语（2026-12-27）
- **Liquid Glass / 液态玻璃** — 苹果半透明折射材质，只用于导航/控制层。「毛玻璃只用于顶栏/抽屉功能层，内容层禁用，繁忙背景降透明度保可读」
- **Material 3 Expressive / M3表达版** — 弹簧物理动效+35种形状变形。「动效分standard/expressive两档弹簧，按钮组可变形」
- **Generative UI / 生成式UI** — AI直接长出真组件而非回文字。「注册组件为工具，Agent渲染图表/表单；模型只能在组件目录内选」
- **Human-in-the-loop / 人工审批** — 关键动作先让人点头。「工具调用前加审批卡：批准/拒绝/改参数」
- **Anchor Positioning / 锚点定位** — 气泡自动贴按钮、贴边翻转。「tooltip/popover用CSS锚点定位+position-try-fallbacks」
- **Cross-document View Transition / 跨文档视图过渡** — 换页元素平滑变形。「跨页转场用原生View Transitions共享元素约300ms」
- **sibling-index() / 原生交错** — 一行CSS做stagger。「transition-delay:calc(sibling-index()*40ms)」
- **Popover API / 原生弹层** — 顶层渲染、点外关闭、Esc自带。「菜单/对话框用原生popover+closedby」
- **@starting-style / 入场起始样式** — display:none也能过渡。「弹层入场@starting-style+allow-discrete」
- **Container Style Query / 容器样式查询** — 按容器变量切变体。「@container style(--variant:featured)」
- **contrast-color() / 自动对比色** — 背景变文字自动黑白翻转。「文字色用contrast-color()并验4.5:1」
- **base-select / 可定制下拉** — 原生select可改样式放图标。「appearance:base-select渐进增强+@supports兜底」
- **text-box Trim / 文字盒修剪** — padding说多少是多少。「text-box:trim-both cap alphabetic真垂直居中」
- **Soft-body Physics / 软体物理** — 控件像果冻形变回弹。「形变克制且尊重reduced-motion」
- **Search by Look / 按长相搜** — 大白话描述审美找区块。「按区块描述长相搜参考，不翻整页」
- **Motion Tokens / 动效令牌** — 动效参数统一字典。「能量×材质两轴控制弹簧感」
- **DTCG Tokens / 令牌交换格式** — tokens跨工具无损搬运。「原始→语义→组件三级，W3C DTCG格式」
- **Color Scarcity / 颜色稀缺** — 主色只在关键流程出现。「营销面黑按钮，钴蓝只在购买流」
- **Baseline / 基线可用** — 三大引擎都支持可上生产。「新CSS先查Baseline状态再用，Interop清单巡检」

## 查新M新增术语（2026-12-27）
- **Art Direction / 艺术指导** — 先定方向再落地。「先给3个方向选一，再截图验证」
- **Visual Editing / 可视化编辑** — 真页面点哪改哪回写代码。「改动同步回组件源码」
- **Semantic Component Classes / 语义组件类** — btn/card按用途命名。「换主题只改data-theme」
- **Design Tokens Build / 令牌构建** — 一份tokens生成各平台。「原始→语义→组件三级输出CSS变量」
- **Component API Design / 组件API设计** — props/事件/插槽定法。「props最小集、插槽留扩展点」

## 2026-12-28 · 按场景使用术语

- **focusgroup / 原生焦点组**、**Gap Decorations / 间隙装饰线**、**text-fit / 文字自适应填充**。给工具栏加方向键导航，先检测 focusgroup 支持，旧浏览器回退到 roving tabindex。标题放大至 200% 时不可截断。
- **Consistency / 一致性**、**Design Tokens / 设计令牌**。提取两个页面的颜色和间距变量，统一同级按钮的尺寸与焦点态，列出兼容旧版的映射。
- **Interactive Component Gallery / 可交互组件画廊**、**MCP Component Lookup / MCP查组件**。先用组件示例验证键盘、禁用与加载状态。有 MCP 时按组件名查接口，未确认商用许可前仅做选型参考。
- **Wizard / 向导式多步流程**、**Headless Primitives / 无样式原语**。把结账分成地址、配送、确认三步。回退后保留输入，失败时聚焦第一个错误字段。
- **Density / 密度**、**Shape Mode / 形状模式**。用同一组变量切换紧凑、标准、宽松三档密度，分别检查行高、圆角与点击区域。
- **Motion Score / 动效性能分级**、**Copy-in Animated Section / 复制式动效区块**。为区块做一次 180ms 的淡入，记录低端设备帧耗时，减少动态效果时直接显示内容。
- **Visual Keyframe Editor / 可视化关键帧编辑器**、**Save-to-Code / 改动写回源码**。给展开动画标出 0、100、220ms 三个关键帧，对比写回源码前后的差异，保持动作可逆。
- **Sketch Loop / 素描循环**、**Canvas / 画布**。初始化画布一次，每帧只更新运动对象。切到后台时暂停循环，窗口变化后按比例重绘。
- **Spring Physics / 弹簧物理**、**Tabular Numerals / 等宽数字**。数字看板使用等宽数字，弹簧仅用于位置过渡。连续刷新三次，检查列宽不跳动。
- **Agent State Animation / Agent状态动效**、**Voice Orb / 语音光球**。把待机、聆听、处理中、失败映射为可区分的图形与文字。没有真实音量输入时只显示状态。
- **Chat State Coverage / 聊天全状态覆盖**、**Tool Call UI / 工具调用界面**。为对话补齐空态、流式、待审批、拒绝、失败和重试。拒绝后不执行工具，重试时不能重复提交。
- **Structural Redesign / 结构性重设计**、**Design Archive / 设计存档**。保留标题、来源、分数和评论入口，给出两种列表层级，并逐项检查重排后是否遗漏内容。
- **Single Gesture System / 单一手势系统**、**Color-as-System / 色彩即系统**。用一个向上的动作连接首屏和章节标题，采用单一字体和一组主色，关掉动画后仍能识别层级。
- **UI Spec Capture / 界面规格捕获**、**Design Token Export / 设计令牌导出**。只从获准使用的页面提取字号、颜色和间距，映射为项目变量，注明无法测量的属性。
- **Design System / 设计系统**、**FAB / 悬浮操作按钮（Floating Action Button）**、**Batch Actions / 批量操作**、**Toolbar / 工具栏**。移动端新建动作与后台批量操作分别选型。只沿用一套组件规范，并验证键盘与触控路径。
- **Semantic Color / 语义色**、**Design Tokens / 设计令牌**。把地图之外的面板降为中性色，只给警告和当前操作保留语义色，并加文字说明。
- **Design Language System / 设计语言系统**、**Card / 卡片**。为列表卡片定义图片比例、标题和价格的优先级，手机单列、平板双列，保持相同阅读顺序。
- **Design Taste Profile / 设计品味档案**、**Direction Canvas / 方向画布**。将三个偏好案例各提炼为一条可执行规则。保持文案不变，比较两个首屏的层级和密度。
- **Token Extraction / 令牌抽取**、**Contrast Verification / 对比度校验**。先抽取颜色变量，再算正文对比度，低于 4.5:1 时提供调整值并复测深浅主题。
- **Layered Design Guides / 分层设计指南**、**Measured UI Audit / 实测式UI审计**。按任务、布局、组件和验收拆解设计。实测 375px 与 1440px 的溢出、字号和焦点可见性。
- **Design Tokens / 设计令牌**、**DESIGN.md / 设计系统文件**。从参考风格提炼字阶、留白和圆角并写入 DESIGN.md，保留自有品牌标识，避免照搬参考页面。
- **Theme / 主题**、**Font Pairing / 字体搭配**。给页面试两组标题与正文字体组合，长标题和中文缺字场景都要测试回退字体。
- **Visual QA / 视觉验收**、**Playwright / Playwright**。用 Playwright 走一遍填写、回退、修改和提交，核对回执，保留失败截图及控制台错误。
- **Brand Guidelines / 品牌规范**、**Brand Identity / 品牌身份**。把主色、字体、标志安全距离和禁用组合写进品牌规范，再检查页面是否有例外。
- **Animated Icon / 动效图标**、**Icon Grid Consistency / 图标网格一致性**。统一 24px 图标网格和描边，成功状态只播放一次动效，减少动态效果时保留静态符号。
- **Pixel Icon / 像素图标**、**16×16 Grid / 16格网格**。以 16×16 网格画出图标，按整数倍缩放并检查像素边缘，操作按钮补充可访问名称。
