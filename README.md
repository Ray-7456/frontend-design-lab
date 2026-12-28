# Frontend Design Lab（前端设计实验室）

**从一句需求到能落地的界面。** · **Go from a rough brief to a working interface.**

[中文](#中文) · [English](#english) · [下载 Skill / Download](https://github.com/Ray-7456/frontend-design-lab/releases/download/v1.4.0/frontend-design-lab.zip) · [致谢 / Credits](ACKNOWLEDGEMENTS.md) · [资源明细 / Sources](data/credits.csv)

| ① 先选方向 · Choose a direction | ② 再看首屏 · See the result |
| --- | --- |
| ![同一家蛋糕店的三种风格](docs/directions-ZH.png) | ![酒红色蛋糕店商品预订页](docs/shop-ZH.png) |

[观看 40 秒双语演示 / Watch the bilingual demo](https://github.com/Ray-7456/agent-launch-film#中文) · 案例由 Agent Launch Film 编排，图片另行生成。The demo uses scripted motion and separately generated photography.

## v1.4.0 · 切换选项后，画面应该怎么变？

选中「流式」，把每字间隔从 40 ms 改成 60 ms。输出里的 `selected` 记录本次选择，`task_prompt` 可直接交给编程助手，`checks` 列出应验证的画面变化、边界值、复位和减少动态效果模式。

```sh
python -X utf8 scripts/find.py --demo chatcn --set 聊天状态=流式 --set 流式速度=60ms
```

`--set` 支持唯一前缀，可重复指定不同字段。字段名含空格时给整个参数加引号。运行命令只生成要求，不会打开网页或代替视觉验收。

**Try a different interaction.** Run the command above from the frontend skill folder. Use repeatable `--set` fields to choose a state and valid slider values. The result includes a ready-to-use design prompt and observable checks. The command does not run a browser.

### 查询可选项与范围

> 帮我做一个聊天审批卡。展示等待、批准、拒绝和失败四种状态，拒绝后不能调用工具。先给我验收步骤。

451 条资源均已关联交互说明，包括 54 条专门设计的示例和按 59 种机制归类的 397 条示例。[DSH 版](https://github.com/Ray-7456/dsh-design-and-film)提供相同的检索能力。运行下面的命令可查看 chatcn 的状态选项和流式输出间隔（10–120 ms，默认 40 ms）。

```sh
python -X utf8 scripts/find.py "聊天审批" --limit 2
python -X utf8 scripts/find.py --demo chatcn
```

Python 3.10+，无需额外依赖。返回设计参考与参数，无需下载原网页。5 条共用链接的 CSS 资源已按实际主题调整，标为 `adapted`。离线页面本身不随包分发。

**Search by interaction, then inspect one ID.** All 451 resources have interaction notes. The 54 custom examples and 397 examples across 59 patterns include state choices, control ranges where applicable and design prompts. The commands above work offline with Python 3.10+. The original HTML application is separate.

<a id="english"></a>

## English

**Try it in WorkBuddy.** Open Skills → SkillHub, search for `frontend-design-lab` and install. Start a task with the following prompt.

> Build a mobile pickup page for my cake shop. Show three visual directions first. Explain the typography, color palette and booking button in each. Wait for my choice before writing code.

Expect a brief, a comparison and a spec you can implement. Give your coding assistant a project directory if you want working code. The catalog works locally. Opening reference sites requires internet access. Images and hosting are supplied separately.

[View the English design options](docs/directions-EN.png) · [See the selected design](docs/shop-EN.png) · [Authors and repositories](ACKNOWLEDGEMENTS.md)

Turn **451 curated frontend design resources (13 categories)** into something your AI agent can actually use: route by scenario, pick the right components, generate prompts with real terminology and parameters, and audit designs to remove the generic "AI look".

Core idea: **every effect has a name.** Name the term first, give parameters second, verify last — never just say "make it more premium / smoother".

### What problem does it solve?

Collecting resources is easy; knowing which one to pick is hard. This repo is not a dictionary — it is a decision workflow for agents:

1. **Trigger** — the SKILL.md description tells the agent when to load this skill (building pages, restyling UI, adding animation, choosing a component library, de-AI-fying a design…).
2. **Route** — a scenario decision table: landing page / dashboard / AI interface / animation / typography / color / 3D and more (13 scenarios) → relevant categories → first-choice resources → why.
3. **Select** — curated picks per category (`references/resources-map.md`) plus the full dataset (`data/resources.json`), matched to your stack and needs.
4. **Execute** — a terminology glossary, prompt templates, an audit checklist, and hard numeric rules, so the result is not just "working" but genuinely good.

### Features

- 451 resources across 13 categories, each with why it's good, related terms, license, and verification date
- Scenario routing table so agents don't search 451 entries blindly
- Bilingual terminology glossary (term + plain-language explanation + how to say it to an agent)
- Prompt templates for new pages, redesigns, animation, color, and typography
- Design audit checklist and hard rules (type scale, spacing, contrast, motion timing…)
- Continuously updated: new resources are scouted, deduplicated, and filed by category

### Build Me mode (no frontend experience needed)

Don't know the terminology? Just say **"build me…"** in plain language — e.g. "build me a page to sell cakes, make it look premium". The agent switches to Build Me mode (`references/build-me.md`): it interviews you in plain language, one question at a time with options (who is it for? what should visitors do? what feeling — clean like Apple, lively, or luxurious?), then translates your answers into a professional spec (scenario, components, motion, color, parameters) for you to confirm before building. You never need to know the jargon. Say "turn it off" anytime, or it exits automatically once your needs are clear.

### Installation & Usage

#### As an Agent Skill

Clone this repo into your agent's skills directory (for tools that support SKILL.md, e.g. Claude Code / Codex / Cursor — check your tool's docs for the exact path):

```bash
git clone https://github.com/Ray-7456/frontend-design-lab frontend-design-lab
```

Then just ask, for example:

- "Build me a SaaS landing page that feels premium"
- "This dashboard looks too templated — audit and redesign it"
- "Add a smooth page transition animation"
- "Which component library should I use for a React project?"

The agent routes by scenario, names terms and parameters, produces an executable plan, and self-checks against the checklist.

#### Data only

`data/resources.json` is the full structured dataset, searchable directly. Fields: `id`, `name`, `url`, `category`, `tags`, `why_good`, `interactive`, `terms`, `update_source`, `license`, `verified_at`, `source`. Note: category values are in Chinese (see the table below).

### Categories (13 categories, 451 resources)

| Category | Count | What's inside |
|---|---|---|
| UI Component Libraries（UI组件库） | 64 | shadcn/ui, Radix, Mantine, Ant Design, Naive UI, daisyUI… |
| Chinese Cases & People to Follow（中文案例与跟踪名单） | 60 | Chinese authors, columns, big-tech design system postmortems |
| Agent Skills & DESIGN.md（Agent Skill与DESIGN.md） | 62 | Design skills for agents, brand DESIGN.md files, de-AI tools |
| Animation Libraries & Dictionaries（动效库与词典） | 41 | Motion, GSAP, transitions.dev, easing & transition dictionaries |
| Inspiration & Case Studies（灵感案例） | 32 | Refero, Mobbin, Awwwards, real products and award sites |
| Design Tools（设计工具） | 34 | Figma ecosystem, AI design tools, token tools |
| Assets & Fonts（素材与字体） | 26 | Lucide icons, Chinese & Latin fonts, asset sites |
| Interactive Tutorials（交互式教程） | 20 | Cuvii typography notes, Josh Comeau, Rauno Craft… |
| Design Principles（设计原理） | 20 | Refactoring UI principles, Laws of UX, component architecture |
| 3D & Visualization（3D与可视化） | 22 | react-three-fiber, Paper Shaders, graphs and charts |
| Design Guidelines（设计规范） | 21 | Apple HIG, Material 3, Style Dictionary, design.md format |
| AI Interface Components（AI界面组件） | 17 | assistant-ui, A2UI, json-render, OpenUI, CopilotKit |
| Agent Video Production（Agent视频制作） | 32 | HyperFrames, Remotion, video-shotcraft, huashu-motion, WhisperX, CosyVoice… |

### License

MIT. Principles and terminology are distilled with attribution; paid content is never reproduced. See the Chinese section below for update workflow, contributing, and copyright details.

---

<a id="中文"></a>

## 中文

### 装好后第一句怎么说？

在 WorkBuddy 的「专家·技能·连接器 → 技能 → SkillHub」搜索 `frontend-design-lab`，安装后点「去试试」。也可以下载顶部 ZIP，把解压后的同名目录放入助手的技能目录。

> 用前端设计实验室帮我做一个蛋糕店手机预订页。先给三种方向，各说清字体、颜色和预订按钮怎么设计。等我选好，再写代码。

已有页面时可以这样问。

> 请保留我的品牌色和页面内容，找出最影响手机阅读的三个问题。给我修改前后的字号、间距和按钮尺寸，再列一份验收清单。

**你会得到什么？** 先确认用户和任务，再比较设计方案。选好后得到可以执行的参数和检查方法。比如预约页先突出可选时间，让所选时间和回执保持一致，再分别检查窄屏、键盘操作与按钮反馈。

**使用前注意**。索引可本地读取，查看外部案例需要联网。改代码需要有项目读写权限的助手。案例图、托管服务与云端生图不随包提供。请先备份项目，按原站许可使用字体、图片和组件。查看 [作者与仓库致谢](ACKNOWLEDGEMENTS.md) 和 [451 条来源明细](data/credits.csv)。

把 **451 条前端设计资源（13 大类）** 变成 Agent 能用的能力：按场景路由选型、用术语+参数生成提示词、按清单审查去 AI 味。

核心思路：**效果都有名字。** 先报术语、再给参数、最后验收——不要凭感觉描述「高级一点、丝滑一点」。

## 它解决什么问题

收集资源不难，难的是 Agent 用的时候知道该挑哪个。本仓库不是一本词典，是一套决策流程：

1. **触发** — SKILL.md 的描述写清什么场景该用（做页面、改 UI、加动效、选组件库、去 AI 味…），Agent 自动匹配加载。
2. **路由** — 场景决策表：落地页 / 后台 / AI 界面 / 动效 / 排版 / 配色 / 3D 等 13 种场景 → 对应分类 → 首选资源 → 为什么。
3. **选型** — 每类精选代表作（references/resources-map.md）+ 全量数据（data/resources.json），按技术栈与需求对号入座。
4. **执行规范** — 术语词典、提示词模板、审查清单、硬规则数值，让界面不只是「能用」，而是优秀。

## Build Me 模式（不懂前端也能用）

说不出专业术语没关系，直接用大白话说 **「帮我做个……」**，比如「帮我做个卖蛋糕的页面，看着高级点」。Agent 会进入 Build Me 模式（references/build-me.md）：用大白话访谈你，一次一个问题、给选项不用打字（给谁看？想让人看完做什么？喜欢什么感觉，苹果那种干净、热闹活泼、还是高级奢华？），再把你的回答翻译成专业规格（场景、组件、动效、配色、参数）生成确认单，你点头才开工。全程不用懂术语；随时说「关掉」即可退出，需求明确后也会自动退出。

## 安装用法

### 作为 Agent Skill 使用

把本仓库克隆到你的 Agent 的 skills 目录（以支持 SKILL.md 的工具为例，如 Claude Code / Codex / Cursor 等，具体路径以各工具文档为准）：

```bash
git clone https://github.com/Ray-7456/frontend-design-lab frontend-design-lab
```

然后正常提需求即可，例如：

- 「帮我做一个 SaaS 落地页，要有高级感」
- 「这个后台界面太模板了，帮我审查改版」
- 「给页面加一个丝滑的转场动效」
- 「React 项目选哪个组件库好？」

Agent 会按场景路由查资源、报术语和参数、生成可执行方案，并按清单自查。

### 只查数据

`data/resources.json` 是结构化全量数据，可直接检索：

```bash
# 按分类筛选（示例：动效库与词典）
python3 -c "import json; d=json.load(open('data/resources.json')); print([x['name'] for x in d if x['category']=='动效库与词典'])"
```

字段：`id`、`name`、`url`、`category`、`tags`、`why_good`（为什么好）、`interactive`（适合做成什么交互）、`terms`（相关术语）、`update_source`、`license`、`verified_at`、`source`。

## 分类一览（13 大类，451 条）

| 分类 | 条数 | 收什么 |
|---|---|---|
| UI组件库 | 64 | shadcn/ui、Radix、Mantine、Ant Design、Naive UI、daisyUI… |
| 中文案例与跟踪名单 | 60 | 国内作者、专栏、大厂设计系统复盘、值得长期跟踪的人 |
| Agent Skill与DESIGN.md | 62 | 给 Agent 用的设计 skill、品牌 DESIGN.md、去 AI 味工具 |
| 动效库与词典 | 41 | Motion、GSAP、transitions.dev、缓动与转场词典 |
| 灵感案例 | 32 | Refero、Mobbin、Awwwards、真实产品与获奖站 |
| 设计工具 | 34 | Figma 及周边、AI 设计工具、token 工具 |
| 素材与字体 | 26 | Lucide 图标、中英文字体、素材站 |
| 交互式教程 | 20 | Cuvii 排版笔记、Josh Comeau、Rauno Craft… |
| 设计原理 | 20 | Refactoring UI 原则、Laws of UX、组件库架构 |
| 3D与可视化 | 22 | react-three-fiber、Paper Shaders、图谱与图表 |
| 设计规范 | 21 | Apple HIG、Material 3、Style Dictionary、design.md 格式 |
| AI界面组件 | 17 | assistant-ui、A2UI、json-render、OpenUI、CopilotKit |
| Agent视频制作 | 32 | HyperFrames、Remotion、video-shotcraft、花叔huashu-motion、WhisperX、CosyVoice… |

## 仓库结构

```
frontend-design-lab/
├── SKILL.md                    # 触发描述、场景路由决策表、工作流、硬规则
├── README.md                   # 本文件
├── LICENSE                     # MIT
├── references/
│   ├── terms.md                # 术语词典（中英文+通俗解释+给 Agent 的说法）
│   ├── resources-map.md        # 13 大类精选资源地图
│   ├── prompt-templates.md     # 提示词模板
│   ├── checklist.md            # 设计审查清单
│   └── build-me.md             # Build Me 大白话访谈模式
├── scripts/find.py            # 本地检索与交互参数查询
└── data/
    ├── interactions.json       # 每条资源的交互选项与参数
    ├── credits.csv             # 来源与署名
    └── resources.json          # 全量 451 条结构化数据
```

## 如何更新

资源会持续查新纳入。维护流程：

1. **查新**：定期遍历 GitHub、X、掘金、小红书等平台，找未收录的优秀前端设计资源。
2. **去重**：与 `data/resources.json` 按名称/URL 比对，已收录的只更新 `verified_at` 与说明，不重复添加。
3. **归档**：新资源按 13 大类归类，补齐全字段（尤其 `why_good`、`terms`、`license`）。
4. **同步**：更新 references/resources-map.md 精选与计数、terms.md 新术语、SKILL.md 路由表（如有新场景/首选变化）。
5. **校验**：JSON 合法、id 唯一、计数与各文件一致、链接可达。

## 贡献方式

欢迎 PR / Issue：

- **推荐资源**：说明名称、链接、所属分类、为什么好、适合什么场景。宁缺毋滥，只要真优秀的。
- **修正信息**：链接失效、项目更名/停更、许可变更，请附证据链接。
- **改进路由与规则**：场景决策表、硬规则数值有更好的取舍，欢迎讨论并附案例。

提交前请确保：数据文件 JSON 合法、条目字段齐全、不搬运付费内容原文（只提炼原则并标注出处）。

## 版权说明

- 本仓库代码与文案采用 **MIT** 许可（见 LICENSE）。
- 只提炼原则与术语，不搬运付费内容（Refactoring UI、animations.dev、Devouring Details 等只总结原则并标注出处）。
- 文章类资源版权归原作者，本仓库只收录标题、链接与一句话点评。
- 资源名称与商标归各自所有者，收录不代表背书；各条目许可见 resources.json 的 `license` 字段。
