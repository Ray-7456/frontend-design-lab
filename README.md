# Frontend Design Lab（前端设计实验室）

把 **362 条前端设计资源（12 大类）** 变成 Agent 能用的能力：按场景路由选型、用术语+参数生成提示词、按清单审查去 AI 味。

核心思路：**效果都有名字。** 先报术语、再给参数、最后验收——不要凭感觉描述「高级一点、丝滑一点」。

## 它解决什么问题

收集资源不难，难的是 Agent 用的时候知道该挑哪个。本仓库不是一本词典，是一套决策流程：

1. **触发** — SKILL.md 的描述写清什么场景该用（做页面、改 UI、加动效、选组件库、去 AI 味…），Agent 自动匹配加载。
2. **路由** — 场景决策表：落地页 / 后台 / AI 界面 / 动效 / 排版 / 配色 / 3D 等 12 种场景 → 对应分类 → 首选资源 → 为什么。
3. **选型** — 每类精选代表作（references/resources-map.md）+ 全量数据（data/resources.json），按技术栈与需求对号入座。
4. **执行规范** — 术语词典、提示词模板、审查清单、硬规则数值，让界面不只是「能用」，而是优秀。

## 安装用法

### 作为 Agent Skill 使用

把本仓库克隆到你的 Agent 的 skills 目录（以支持 SKILL.md 的工具为例，如 Claude Code / Codex / Cursor 等，具体路径以各工具文档为准）：

```bash
git clone <本仓库地址> frontend-design-lab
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

## 分类一览（12 大类，362 条）

| 分类 | 条数 | 收什么 |
|---|---|---|
| UI组件库 | 59 | shadcn/ui、Radix、Mantine、Ant Design、Naive UI、daisyUI… |
| 中文案例与跟踪名单 | 59 | 国内作者、专栏、大厂设计系统复盘、值得长期跟踪的人 |
| Agent Skill与DESIGN.md | 47 | 给 Agent 用的设计 skill、品牌 DESIGN.md、去 AI 味工具 |
| 动效库与词典 | 34 | Motion、GSAP、transitions.dev、缓动与转场词典 |
| 灵感案例 | 29 | Refero、Mobbin、Awwwards、真实产品与获奖站 |
| 设计工具 | 29 | Figma 及周边、AI 设计工具、token 工具 |
| 素材与字体 | 22 | Lucide 图标、中英文字体、素材站 |
| 交互式教程 | 18 | Cuvii 排版笔记、Josh Comeau、Rauno Craft… |
| 设计原理 | 18 | Refactoring UI 原则、Laws of UX、组件库架构 |
| 3D与可视化 | 18 | react-three-fiber、Paper Shaders、图谱与图表 |
| 设计规范 | 16 | Apple HIG、Material 3、Style Dictionary、design.md 格式 |
| AI界面组件 | 13 | assistant-ui、A2UI、json-render、OpenUI、CopilotKit |

## 仓库结构

```
frontend-design-lab/
├── SKILL.md                    # 触发描述、场景路由决策表、工作流、硬规则
├── README.md                   # 本文件
├── LICENSE                     # MIT
├── references/
│   ├── terms.md                # 术语词典（中英文+通俗解释+给 Agent 的说法）
│   ├── resources-map.md        # 12 大类精选资源地图
│   ├── prompt-templates.md     # 提示词模板
│   └── checklist.md            # 设计审查清单
└── data/
    └── resources.json          # 全量 362 条结构化数据
```

## 如何更新

资源会持续查新纳入。维护流程：

1. **查新**：定期遍历 GitHub、X、掘金、小红书等平台，找未收录的优秀前端设计资源。
2. **去重**：与 `data/resources.json` 按名称/URL 比对，已收录的只更新 `verified_at` 与说明，不重复添加。
3. **归档**：新资源按 12 大类归类，补齐全字段（尤其 `why_good`、`terms`、`license`）。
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
