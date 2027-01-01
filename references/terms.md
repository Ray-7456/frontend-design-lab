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

## 2026-12-29 每日查新新增术语
- **Design Token Export / 设计令牌导出** — 调好的颜色字体打包成代码能直接用的变量文件。「Material配色定稿后导出W3C token/Figma变量，不要手抄色值进代码」
- **corner-shape / 圆角形状** — 圆角不只是半径，还能选超椭圆/斜切/缺口等形状。「卡片用corner-shape:squircle做超椭圆圆角，@supports兜底普通border-radius」
- **CSS @function / CSS自定义函数** — 在样式表里定义可复用的计算函数。「色阶用@function --tint()一处定义，全站调用，不要复制粘贴色值」
- **Export QA / 导出自查** — 成片导出前自动检查掉速、字幕可读时机与色彩。「视频导出前跑自查：掉速段落、可读时机、帧/音频/色彩校验全过再交付」
- **A/B Skill Evaluation / 技能对照实测** — 同一任务装与不装各跑一遍比效果，不看宣传看结果。「装skill前先查对照实测卡片，只装有实测增益的，排除名单里的不要装」
- **Countable Design Rules / 可数设计规则** — 把品味写成能数出来的上限，Agent才执行得准。「全站最多2种字体、正文最多3种字号，禁眉标与装饰chip，交付前双端截图自查」
- **Spec Conformance Matrix / 规范一致性矩阵** — 每个属性对着官方规范逐项打勾的公开清单。「选组件库先看一致性矩阵，属性级对规范实测过的优先」
- **llms.txt / 给大模型的文档入口** — 网站专门给AI准备的纯文本说明书。「后台表格用ProTable，查文档先读llms.txt再写代码，不要凭记忆猜API」
- **Interaction Reference / 交互参考录屏** — 真实产品怎么动的录像，比静态截图更能学手感。「做动效前先找同类真实App录屏拆时长与缓动，再写自己的参数」
- **Theme Transplant / 主题移植** — 把一套视觉主题整套换到已有组件库上。「换主题用DESIGN.md整套移植并自动校验深浅对比度，不要逐个组件改色」
- **Taste as Choice / 品味即选择题** — 不让用户形容高级感，直接给两个方案选。「UI方向拿不准时先出两个草图让我选，选完再进真实代码库构建」
- **PAD Emotion Model / 愉悦-唤醒-支配情绪模型** — 用三个坐标连续调情绪，而不是切表情包。「Agent头像情绪用愉悦/唤醒/支配三坐标连续过渡，视线指向刚推荐的操作」
- **Animated Icon / 动效图标** — 图标hover时有小动画反馈，风格全站统一。「图标统一风格现画带hover动效，画完截图自检再入库」
- **Skill Combination by Scenario / 按场景组skill** — 不同活配不同组合，全装反而互相打架。「按场景选2个skill组合：官网taste+frontend-design，后台impeccable+agent-browser」
- **ScrollTrigger Cleanup / 滚动触发清理** — 组件卸载时杀掉滚动动画，防泄漏与串台。「GSAP动效按官方skill写：transform优先、ScrollTrigger卸载清理、尊重reduced-motion」
- **Headless UI / 无头组件** — 只给行为和无障碍，样式自己定，三端共用一份逻辑。「同一Dialog三端共用无头内核，样式走DTCG令牌，不要三端各写一套」
- **Popover API / 原生弹出层** — 浏览器自带的菜单/提示弹出，不用自己写定位与关闭逻辑。「菜单用原生popover+popovertarget，不要手写46行JS胶水」
- **Motion Design Toolchain / 动效设计工具链** — 动效稿能导入、能被Agent调用修改，不是一次性导出。「动效稿导入后用MCP让Agent改参数，不要导出成死视频再返工」
- **HIG Audit / 人机界面规范审查** — 拿Apple官方规范逐条查界面违规。「移动端界面按Apple HIG skill逐条审查，违规给位置与改法」

## 2027-01-01 每日查新新增术语
- **Agent Interface Pattern / Agent界面模式** — 把agent工作台/研究聊天/语音记忆做成完整可复制的界面零件。「AI界面先选完整agent模式组件，再换成自己的数据」
- **Offline Component Index / 离线组件索引** — 把海量现成组件做成本地可搜目录，写之前先查有没有现成的。「造组件前先查离线组件索引，命中就装现成的并核license」
- **Sonic Feedback / UI声音反馈** — 点击/成功/报错各有合成音色，材质和强弱可调。「给关键交互加合成UI音：语义cue×材质×强调档，零音频文件」
- **Deterministic Avatar / 确定性头像** — 同一个名字永远生成同一张脸，不用存图片。「默认头像用确定性SVG生成：同名同脸」
- **Single Token Schema / 单一Token模式源** — 一份token定义编译出各平台样式。「设计系统用单一token schema编译多平台，配离线合规审计」
- **Print Stylesheet / 打印样式与保色** — 导出PDF时强制保留深色背景并控制分页断点。「深色报告导出PDF：print-color-adjust:exact+固定A4分页+内联SVG」
- **Layered Animation / 分层动画与旋转轴心** — 把角色拆部位，每部位绕自己的关节转。「角色动画拆层并逐部位设transform-origin」
- **Conversational Timeline Editing / 对话式时间线剪辑** — 用说话改真实时间线，改完还能手调和撤销。「Agent剪辑要落到可编辑多轨时间线」
- **Motion Craft Rules / 动效手艺规则** — 弹簧不用线性、多属性同入场、错峰、抽帧自检。「Remotion动效守硬规则：弹簧缓动+stagger错峰+抽帧检查」
- **Design Agent Orchestration / 设计Agent编排** — 多个专职agent按流程交接，无障碍全程在场。「复杂设计任务用多agent流水线，每步留交接物与审批点」
