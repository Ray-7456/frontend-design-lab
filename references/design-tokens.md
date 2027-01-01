# Design Tokens（可直接复制）

> 用法：整段贴进项目 CSS，再按品牌换 `--accent-*` 一处。不要裸色值乱飞，所有颜色走语义 token。对比度为设计目标值，落地后仍须用工具实测（正文 ≥4.5:1，大标题 ≥3:1），深浅双主题分别验，不许黑压黑/白压白。

## 语义色（oklch，深浅双主题）

```css
:root{
  /* 中性色阶：冷灰带极轻蓝调，避免米白+青绿的AI模板脸 */
  --bg:        oklch(98.5% 0.003 250);
  --surface:   oklch(100% 0 0);
  --surface-2: oklch(96.5% 0.004 250);
  --border:    oklch(90% 0.006 250);
  --text:      oklch(22% 0.012 250);   /* on --bg ≈ 13:1 */
  --text-2:    oklch(42% 0.012 250);   /* on --bg ≈ 7:1 */
  --text-3:    oklch(55% 0.010 250);   /* on --bg ≈ 4.6:1，仅元信息 */
  /* 强调色只用一处（60-30-10 的 10） */
  --accent:    oklch(52% 0.19 27);     /* 信号红示例，可换品牌色 */
  --accent-ink:oklch(100% 0 0);
  --accent-soft:oklch(95% 0.03 27);
  /* 状态色语义命名，不用裸色 */
  --success: oklch(55% 0.14 150);
  --warning: oklch(68% 0.15 75);
  --danger:  oklch(55% 0.20 25);
  --focus-ring: 0 0 0 3px oklch(52% 0.19 27 / .35);
}
[data-theme="dark"]{
  --bg:        oklch(16% 0.008 250);
  --surface:   oklch(20% 0.008 250);
  --surface-2: oklch(24% 0.008 250);
  --border:    oklch(30% 0.010 250);
  --text:      oklch(94% 0.005 250);   /* on --bg ≈ 13:1 */
  --text-2:    oklch(78% 0.008 250);   /* ≈ 8:1 */
  --text-3:    oklch(66% 0.008 250);   /* ≈ 5:1，仅元信息 */
  --accent:    oklch(68% 0.17 27);
  --accent-ink:oklch(16% 0.02 27);
  --accent-soft:oklch(26% 0.05 27);
}
```

规则：弹出层/下拉/抽屉必须比背景抬升一档材质（`--surface` + 明确边框 + 分层阴影），深色下禁止面板与背景同色融为一体。

## 字号阶梯（Type Scale ratio 1.25）

```css
:root{
  --fs-caption:12.5px; --fs-body:15px; --fs-body-lg:16px;
  --fs-h3:19px; --fs-h2:24px; --fs-h1:30px; --fs-display:38px;
  --lh-body:1.65; --lh-title:1.25;
  --tracking-display:-0.03em; --tracking-label:0.09em;
  --measure:720px; /* 中文正文行宽约40字，宽屏必须收束 */
}
body{font-size:var(--fs-body);line-height:var(--lh-body);color:var(--text);background:var(--bg)}
.num{font-variant-numeric:tabular-nums} /* 等宽数字：评分/热度/计数必用 */
```

层级靠字号梯度+字重+灰度三者拉开，只靠灰度=层级过平（AI模板脸主因）。

## 间距 / 圆角 / 阴影 / 动效

```css
:root{
  --sp-1:4px; --sp-2:8px; --sp-3:12px; --sp-4:16px; --sp-6:24px; --sp-8:32px; --sp-12:48px;
  /* 组内 4–6px、组间 24px+，亲密性分组替代分隔线与卡片墙 */
  --r-sm:8px; --r-md:12px; --r-lg:16px; /* 同心圆角：内 = 外 − 间距 */
  --shadow-1:0 1px 2px oklch(20% 0.01 250/.06);
  --shadow-2:0 4px 16px oklch(20% 0.01 250/.08),0 1px 4px oklch(20% 0.01 250/.06);
  --shadow-3:0 16px 48px oklch(20% 0.01 250/.14),0 4px 12px oklch(20% 0.01 250/.08);
  --dur-fast:120ms; --dur:200ms; --dur-slow:280ms; /* UI动效 <300ms */
  --ease-out:cubic-bezier(.16,1,.3,1); --ease-in:cubic-bezier(.7,0,.84,0);
}
.pressable{transition:transform var(--dur-fast) var(--ease-out)}
.pressable:active{transform:scale(.97)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
```

弹出层（抽屉/Sheet/下拉/弹窗）打开关闭必须有动画（transform+opacity，入场 ease-out、退场 ease-in），禁止瞬间消失；不透明、不与下方文字穿透重叠。
