# 开源金融理财与投资系统课 · 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 把 `learn-economics` 从 44 篇进阶投研参考库重构为「25 课主线的系统课程 + 26 篇专题深挖 + 6 篇案例解剖」，并建立可学完、可自测、可分享的学习闭环与 Star 增长入口。

**Architecture:** 新增 `docs/curriculum.json` 作为结构唯一权威（阶段/顺序/归属），页面 frontmatter 管单课元数据；Python 侧 `scripts/curriculum_lib.py` 与 TS 侧 `.vitepress/curriculum.ts` 分别消费同一份 manifest，驱动 VitePress 导航、学习路线页、进度组件、电子书组装与 CI 审计。现有 44 篇正文路径与核心论证保持不变。

**Tech Stack:** VitePress 1.6（Vue 3 + markdown-it-mathjax3）、Python 3 标准库、Canvas 2D API（PNG 导出）、GitHub Actions；零新增运行时依赖。

**Spec:** `docs/superpowers/specs/2026-12-29-learning-curriculum-redesign-design.md`

## Global Constraints

- 现有 `docs/*.md`（38 篇）与 `docs/cases/*.md`（6 篇）文件名与正文核心论证不改；新课放 `docs/curriculum/`，文件名 = 一级标题、不含空格。
- 每篇文档在 `docs/curriculum.json` 中**只出现一次**；主线恰为 25 课，扩展恰为 32 篇（26 深挖 + 6 案例），总计 57 篇。
- 主线课必须具备 `## 3 分钟自测`（含 ≥2 个 `<details>` 折叠答案）与 `## 课后作业`；`38.宏观数据与周期快照` 作为实时参考不设自测与作业。
- 自测与作业使用纯 Markdown + `<details>`，保证 EPUB/XeLaTeX 降级可读；不引入新 npm 包或 Python 第三方库。
- `python3 scripts/audit_repo.py` 与 `npm run docs:build` 在每个 Task 结束时均必须全绿。
- 全部内容保留「不构成投资建议」免责声明与「不喊单、无付费群」定位。
- 许可双轨：正文/图表 CC BY-NC-SA 4.0（保持 `LICENSE` 不变）；`scripts/` 与 `.vitepress/theme/` 代码另附 MIT（`CODE-LICENSE`）。

## Review Focus

以下 5 类情况最容易在实现中出错，且各由指定任务的测试钉住：

1. **每周自动宏观看板改写 `38.宏观数据与周期快照` 后，主线自测/进度是否仍有效** → Task 1 的 manifest 校验断言 `38` 只在 `deepDives`，Task 6b 的审计断言其无自测块。
2. **中文 URL、VitePress `cleanUrls: true` 与 `docPathToKey()` 归一化不一致导致进度条/下一课失效** → Task 4 的校验断言 `MAINLINE_ORDER` 中每个 key 都能映射回 manifest 路径且对应页面构建产物存在。
3. **电子书组装仍依赖 README 编号列表，导致 13 篇新课和阶段顺序丢失** → Task 3 的验收断言 `dist/manuscript.md` 含 57 个一级标题且首章为 L0 第 1 课。
4. **`<InvestCalculators>` / MathJax `$` 货币符号在新增正文中冲突或泄漏进电子书** → `scripts/audit_repo.py` 现有检查继续运行，Task 5a/5b 各跑一次全量审计。
5. **新入门课文偏离项目调性（堆术语、喊单、无数学算例）或作业不可交付** → Task 5a/5b 每课验收清单逐项核对「核心结论 30 秒版 + 生活化算例 + 本土规则 + 2–3 道自测 + 1 个可交付作业」，Task 6b 对 12 篇关卡课做同样核对。

---

## Task 1: 课程清单与共享校验库

**Files:**
- Create: `docs/curriculum.json`
- Create: `scripts/curriculum_lib.py`
- Modify: `scripts/audit_repo.py` (加入 `check_curriculum()`)

**Interfaces:**
- Produces: `scripts/curriculum_lib.py` 暴露 `ROOT`, `load_manifest()`, `iter_stage_entries()`, `ordered_paths()`, `validate_manifest()`, `parse_frontmatter()`, `validate_lesson_frontmatter()`。
- `docs/curriculum.json` schema：`{ "version": "2.0", "requiredLessonCount": 25, "stages": [{ "id": "L0", "title": "...", "subtitle": "...", "duration": "...", "outcome": "...", "mainline": ["docs/..."], "deepDives": ["docs/..."], "cases": ["docs/..."] }] }`。

- [ ] **Step 1: 写 `docs/curriculum.json` 骨架与完整 57 条路径映射**

按设计 §5.2 精确填入：L0 6 课（全部 `docs/curriculum/` 新课）、L1 7 课（全部新课）、L2 主线 4 篇（`docs/股票涨跌的底层原理.md`、`docs/基本面选股与商业分析框架.md`、`docs/年报快速阅读与财务排雷指南.md`、`docs/股票估值方法与安全边际.md`）+ 深挖 2 篇 + 案例 3 篇；L3 主线 2 篇（`docs/美联储利率政策与美债收益率.md`、`docs/中国宏观经济、信用周期与流动性框架.md`）+ 深挖 13 篇（含 `docs/宏观数据与周期快照.md`）；L4 主线 3 篇（`docs/A股市场生态、资金结构与风格轮动框架.md`、`docs/A股周期股、红利股与科技成长股的差异化实战打法.md`、`docs/港股通与离岸中资股实战避坑指南.md`）+ 深挖 3 篇 + 案例 3 篇；L5 主线 3 篇（`docs/卖出艺术、持仓跟踪与动态换股框架.md`、`docs/资金负债端管理、两融杠杆真相与低风险现金增强.md`、`docs/投资组合构建与行为金融学.md`）+ 深挖 8 篇。13 篇新课文件名与设计 §5.2 的 13 个课程标题一致。

- [ ] **Step 2: 实现 `scripts/curriculum_lib.py`**

`validate_manifest()` 返回错误字符串列表，覆盖：路径不存在、跨数组/跨阶段重复、`sum(len(mainline)) != requiredLessonCount`、总数 != 57、阶段 ID 非 `L0..L5`、缺少必需字段。`parse_frontmatter()` 用标准库解析 YAML 子集（顶层标量、`[a, b]` 行内数组、`- ` 块数组），不依赖 PyYAML。`validate_lesson_frontmatter()` 检查 `level ∈ {入门, 进阶, 硬核}`、`minutes` 为正整数、`prerequisites` 为数组、`outcomes` 为非空数组（主线课必需，实时看板 38 豁免），主线课正文含 `## 3 分钟自测`、≥2 个 `<details>` 与 `## 课后作业`。

- [ ] **Step 3: 在 `scripts/audit_repo.py` 接入 `check_curriculum()`，并执行失败用例**

Run: `python3 -c "import sys; sys.path.insert(0,'scripts'); import curriculum_lib as c; m=c.load_manifest(); m['requiredLessonCount']=99; assert c.validate_manifest(m)"`
Expected: 断言通过（校验器能捕获数量错误）。

- [ ] **Step 4: 跑全量审计（此时 frontmatter 与新课尚未补齐，预期仅报契约缺失、不报 manifest 结构错）**

Run: `python3 scripts/audit_repo.py`
Expected: 输出中无 `[Curriculum manifest]` 错误；其余审计通过。

- [ ] **Step 5: Commit**

```bash
git add docs/curriculum.json scripts/curriculum_lib.py scripts/audit_repo.py
git commit -m "feat: add curriculum manifest and shared validator"
```

---

## Task 2: Manifest 驱动的导航与课文头部

**Files:**
- Create: `.vitepress/curriculum.ts`
- Create: `.vitepress/theme/components/LessonHeader.vue`
- Modify: `.vitepress/config.mts` (sidebar 由 manifest 生成)
- Modify: `.vitepress/theme/index.ts` (注册 `'doc-before'` slot)

**Interfaces:**
- Consumes: `docs/curriculum.json`（Task 1）
- Produces: `.vitepress/curriculum.ts` 导出 `curriculum`, `LESSONS_BY_PATH: Record<string, { stage: Stage; kind: 'mainline' | 'deepDives' | 'cases'; order: number }>`, `MAINLINE_ORDER: string[]`, `docPathToKey(p: string): string`, `nextMainlineLesson(key: string): string | null`。

- [ ] **Step 1: 写 `.vitepress/curriculum.ts`**

`docPathToKey()` 将 `docs/<rel>.md` 转为 `/<rel>`（与 `DocStarBanner.vue` 的 `normalizedPath` 一致）；`nextMainlineLesson()` 返回主线下一课的 key，末课返回 `null`。

- [ ] **Step 2: 重写 `.vitepress/config.mts` 的 `sidebar`**

由 `curriculum.stages` 生成分组：每组标题用 `阶段 ID · 中文标题`（如 `L0 · 理财地基`），`items` 顺序为 `mainline` → `deepDives` → `cases`，带 `required` 标记的文本（主线前缀 `✅` 可选，深挖无前缀）；移除原手写 230 行侧边栏，保留 nav、search、footer、editLink、sitemap、head 配置不变。

- [ ] **Step 3: 写 `LessonHeader.vue` 并在 `index.ts` 注册到 `'doc-before'`**

组件用 `useData().page.value.frontmatter` 取 `level/minutes/outcomes/prerequisites`，用 `LESSONS_BY_PATH[normalizedPath]` 取阶段与主线序号；渲染阶段徽章、难度、预计时长、2–3 条学习目标、先修链接及「主线第 N / 25 课」；深挖/案例页只渲染阶段徽章；无 manifest 匹配页（首页、工具页、术语表、FAQ）返回空。

- [ ] **Step 4: 验证构建与导航**

Run: `npm run docs:build`
Expected: 构建成功；`grep -c 'L0 · 理财地基' .vitepress/dist/index.html` ≥ 1；产物中无 Vue 编译错误。

- [ ] **Step 5: Commit**

```bash
git add .vitepress/curriculum.ts .vitepress/config.mts .vitepress/theme/index.ts .vitepress/theme/components/LessonHeader.vue
git commit -m "feat: drive VitePress sidebar and lesson header from curriculum manifest"
```

---

## Task 3: 电子书按课程顺序组装

**Files:**
- Modify: `scripts/build-ebook.py`
- Test: `dist/manuscript.md`（生成物）

**Interfaces:**
- Consumes: `scripts/curriculum_lib.ordered_paths()`（Task 1）

- [ ] **Step 1: 改写 `scripts/build-ebook.py`**

用 `ordered_paths(load_manifest())` 替代 `extract_ordered_notes(readme_text)` 决定章节顺序；前言改写为「第一部分 系统主线课（25 课，按 L0→L5 顺序学完）→ 第二部分 专题深挖（26 篇）→ 第三部分 实战解剖（6 篇）→ 附录模板」，写清 10–12 周学习路径与在线学习路线页链接；保留 `normalize_content()` 与 `ONLINE_CALC_URL` 逻辑；"五合一交互计算器" 文案改为 "六合一交互计算器"。

- [ ] **Step 2: 验证章节数、顺序与洁净度**

Run: `python3 scripts/build-ebook.py && python3 scripts/audit_repo.py`
Expected: 输出 `Assembled 57 notes`；`dist/manuscript.md` 中 `^# ` 标题数为 57 + 前言 + 3 个模板；首个内容章节标题为 `1. 家庭资产负债表与现金流量表`；无 `<InvestCalculators`、无 frontmatter 泄漏。

- [ ] **Step 3: Commit**

```bash
git add scripts/build-ebook.py
git commit -m "feat: assemble ebook in curriculum order"
```

---

## Task 4: 学习路线页、分阶段进度与成果卡导出

**Files:**
- Create: `docs/学习路线.md`
- Create: `.vitepress/theme/components/exportLearningCard.ts`
- Modify: `.vitepress/theme/components/DocStarBanner.vue`
- Modify: `.vitepress/theme/style.css`
- Modify: `.vitepress/config.mts` (nav 增加「学习路线」入口)

**Interfaces:**
- Consumes: `.vitepress/curriculum.ts`（Task 2）
- Produces: `exportLearningCard(data: { completed: number; total: number; stageProgress: { id: string; done: number; total: number }[]; startedAt: string }): void`

- [ ] **Step 1: 写 `docs/学习路线.md`**

六阶段表格：阶段、主题、主线课数与预计周数、通关产出、起点链接；明确「25 课主线 = 100% 通关，26 篇深挖 + 6 篇案例为扩展」；附 L0→L5 的 Mermaid 先修流程图与常见问题。所有链接使用 VitePress 绝对路径（如 `/curriculum/家庭资产负债表与现金流量表`），符合 `audit_repo.py` 的 `/` 开头链接解析。

- [ ] **Step 2: 写 `exportLearningCard.ts`**

纯 Canvas 2D API（参考 `InvestCalculators.vue` 的 `exportPngCard` 画法与深色配色 `#0b1120/#111827/#10b981`），输出 960×540 PNG，含六阶段完成度条、主线进度 `X/25`、开始日期、`github.com/rodson/learn-economics` 与免责声明，触发 `learn-economics-learning-card-<date>.png` 下载；零新依赖。

- [ ] **Step 3: 升级 `DocStarBanner.vue`**

localStorage key 改为 `learn-economics-progress-v2`（首次加载时迁移 v1 读过的路径）；按 `MAINLINE_ORDER` 计算主线完成度 `X/25` 与六阶段分项进度；显示「下一课」直达按钮、`导出学习成果卡 PNG` 按钮；Star 按钮降为次要样式，文案改为「收藏课程，持续追更」。深挖页不显示主线打卡按钮，只显示阶段进度与下一课。

- [ ] **Step 4: 验证全站构建与进度数据一致性**

Run: `npm run docs:build && python3 scripts/audit_repo.py`
Expected: 构建成功；`docs/学习路线.md` 全部链接通过审计；`MAINLINE_ORDER.length === 25`。

- [ ] **Step 5: Commit**

```bash
git add docs/学习路线.md .vitepress/theme/components/exportLearningCard.ts .vitepress/theme/components/DocStarBanner.vue .vitepress/theme/style.css .vitepress/config.mts
git commit -m "feat: add curriculum roadmap, staged progress and shareable learning card"
```

---

## Task 5a: L0 理财地基 6 课 + 6 张信息图

**Files:**
- Create 6 篇：`docs/curriculum/家庭资产负债表与现金流量表.md`、`docs/curriculum/应急金、保险与负债红线.md`、`docs/curriculum/复利、通胀与真实购买力.md`、`docs/curriculum/风险、波动与回撤.md`、`docs/curriculum/账户、交易规则与防骗.md`、`docs/curriculum/目标导向的三层资金架构.md`
- Create: `scripts/generate_curriculum_diagrams.py`（输出 6 张 L0 SVG 到 `docs/assets/diagrams/`，复用 `scripts/generate_diagrams.py` 的 `svg_wrap` 与配色）

**Interfaces:**
- Consumes: `docs/curriculum.json` 的 L0 路径顺序
- Produces: 6 篇满足 Lesson Contract 的入门课文与 6 张 SVG，供 Task 5b 与 Task 6 复核

- [ ] **Step 1: 写 6 篇课文**

每篇 4–8 KB，统一结构：frontmatter（Task 1 契约，`stage` 不写、`level: 入门`、`minutes: 10–18`、`prerequisites` 按序指向前一课、`outcomes` 2–3 条）+ `> **核心结论（30 秒版）**`（2–3 条）+ 1 张对应 SVG 信息图 + 生活化数学算例（如家庭月结余率、应急金覆盖月数、真实购买力 `1/(1+π)^n`、最大回撤恢复所需涨幅 `1/(1-d)-1`）+ A/H 本土规则 + `## 3 分钟自测`（2–3 个 `<details>` 反直觉/算例题）+ `## 课后作业`（1 个可交付物：自己的资产负债表/应急金缺口表/三层账户清单）+ `## 下一课` 链接。第 2 课嵌入 `<InvestCalculators default-tab="margin" :single-mode="true" title="随读随测：杠杆与强平代价测算" />` 作为反面警示。不出现具体个股推荐。

- [ ] **Step 2: 生成 6 张深色主题 SVG 并核对引用**

Run: `python3 scripts/generate_curriculum_diagrams.py --stage L0 && python3 scripts/audit_repo.py`
Expected: 6 个 SVG 文件存在；所有图片相对链接通过断链检查；`[Curriculum]` 契约错误中不含 L0 课程。

- [ ] **Step 3: Commit**

```bash
git add docs/curriculum/ docs/assets/diagrams/ scripts/generate_curriculum_diagrams.py
git commit -m "feat: write L0 personal finance foundation lessons"
```

---

## Task 5b: L1 投资入门 7 课 + 7 张信息图

**Files:**
- Create 7 篇：`docs/curriculum/股票与股权的本质.md`、`docs/curriculum/基金与指数入门.md`、`docs/curriculum/债券与固收入门.md`、`docs/curriculum/定投与再平衡.md`、`docs/curriculum/年报速读入门.md`、`docs/curriculum/估值入门与低 PE 陷阱.md`、`docs/curriculum/第一份完整投资决策.md`
- Modify: `scripts/generate_curriculum_diagrams.py`（增加 `--stage L1` 生成 7 张 SVG）

**Interfaces:**
- Consumes: L0 最后一课作为 L1 第 7 课（`股票与股权的本质`）的 `prerequisites`
- Produces: 7 篇入门课文与 7 张 SVG，其中第 13 课为整门课程的实操作业课

- [ ] **Step 1: 写 7 篇课文并嵌入计算器**

结构与 Task 5a 一致，`level: 入门`。内容边界：`股票与股权的本质` 只讲所有权/分红/回购/长期非零和，把订单簿与边际定价留给 L2 关卡课；`基金与指数入门` 讲宽基/红利/费率/场内场外；`债券与固收入门` 只讲票息/久期直觉/信用风险，不展开 H.4.1；`定投与再平衡` 含历史回测算例；`年报速读入门` 只看营业收入/扣非净利/经营现金流/资产负债率/ROE 五个数；`估值入门与低 PE 陷阱` 讲 PE/PB/股息率与周期顶峰陷阱；`第一份完整投资决策` 引导学生用 [股票核心假设监控卡片](`/templates/股票核心假设监控卡片`) 与六合一计算器完成一次真实分析，给出验收标准。嵌入 `<InvestCalculators>`：第 11 课 `default-tab="redflag"`、第 12 课 `default-tab="dcf"`、第 13 课不带 `single-mode`（完整六合一）。

- [ ] **Step 2: 生成 7 张 SVG 并全量审计**

Run: `python3 scripts/generate_curriculum_diagrams.py --stage L1 && python3 scripts/audit_repo.py`
Expected: 13 篇新课全部满足 Lesson Contract；无断链、无 MathJax `$` 冲突、无电子书泄漏。

- [ ] **Step 3: Commit**

```bash
git add docs/curriculum/ docs/assets/diagrams/ scripts/generate_curriculum_diagrams.py
git commit -m "feat: write L1 investing fundamentals lessons"
```

---

## Task 5c: 新手术语表与 FAQ

**Files:**
- Create: `docs/术语表.md`、`docs/新手FAQ.md`
- Modify: `.vitepress/config.mts` (nav/sidebar 工具组加入两页)

- [ ] **Step 1: 写 `docs/术语表.md`**

按「理财与账户 / 股票与估值 / 基金与债券 / 宏观与周期 / 风险与组合」五组收录 40+ 高频术语，每条「一句话白话解释 + 指向正文链接」；frontmatter 仅 `description`。

- [ ] **Step 2: 写 `docs/新手FAQ.md`**

15–20 问，覆盖「适不适合零基础 / 多少钱开始 / 要不要先开户 / 定投亏了怎么办 / 和荐股号有什么区别 / 学完能达到什么水平 / 如何贡献」；明确「不喊单、不适合追求快速暴富的人」；frontmatter 仅 `description`。

- [ ] **Step 3: 验证并 Commit**

Run: `npm run docs:build && python3 scripts/audit_repo.py`
Expected: 全绿，两页可从导航访问且链接无 404。

```bash
git add docs/术语表.md docs/新手FAQ.md .vitepress/config.mts
git commit -m "feat: add beginner glossary and FAQ"
```

---

## Task 6a: 现有 44 篇补齐 frontmatter 契约

**Files:**
- Modify: 38 个 `docs/*.md` + 6 个 `docs/cases/*.md`（仅顶部 frontmatter）

- [ ] **Step 1: 为现有文档补元数据**

用脚本辅助注入或逐篇编辑，为每篇补 `level`（入门/进阶/硬核，按大纲难度：L2–L5 主线多为进阶、宏观与衍生品多为硬核）、`minutes`（按 `len(text)//350` 取整到 5 的倍数，下限 15）、`prerequisites`（主线课按阶段内顺序指向前一课，深挖与案例可为空）、`outcomes`（2–3 条，从该文「核心结论（30 秒版）」提炼；`docs/宏观数据与周期快照.md` 豁免 outcomes）；保留已有 `description`；`<!-- AUTO-MACRO:START -->` 块及其上下文严禁改动。

- [ ] **Step 2: 运行 frontmatter 契约校验**

Run: `python3 scripts/audit_repo.py`
Expected: 输出中无 `[Lesson frontmatter]` 错误；`docs/宏观数据与周期快照.md` 的 `AUTO-MACRO` 块内容与修改前逐字节一致（用 `git diff docs/宏观数据与周期快照.md` 确认只动了 frontmatter）。

- [ ] **Step 3: Commit**

```bash
git add docs/*.md docs/cases/*.md
git commit -m "chore: add lesson metadata frontmatter to existing docs"
```

---

## Task 6b: 12 篇主线关卡课补齐自测与作业

**Files:**
- Modify: 12 篇主线关卡课（L2 4 篇 + L3 2 篇 + L4 3 篇 + L5 3 篇，清单见 Task 1 Step 1）

- [ ] **Step 1: 逐篇追加练习块**

每篇正文末尾追加 `## 3 分钟自测`（2–3 个 `<details>`，答案回指本文小节，L3 两篇只考机制不考当期数值）、`## 课后作业`（1 个可交付物，优先调用现有计算器或模板）、`## 下一课`（指向 `MAINLINE_ORDER` 的下一课）。不改动原有正文段落、表格、公式与信息图。

- [ ] **Step 2: 主线契约与全量审计**

Run: `python3 scripts/audit_repo.py && npm run docs:build`
Expected: 25 篇主线全部通过 `validate_lesson_frontmatter()`；`docs/宏观数据与周期快照.md` 无 `## 3 分钟自测`；构建与断链检查全绿。

- [ ] **Step 3: Commit**

```bash
git add docs/*.md
git commit -m "feat: add self-checks and assignments to 12 mainline gateway lessons"
```

---

## Task 7a: 首屏与 README 重写

**Files:**
- Create: `docs/public/curriculum-roadmap.svg`
- Modify: `README.md`, `README.en.md`, `docs/index.md`

- [ ] **Step 1: 生成学习路线图 SVG**

`docs/public/curriculum-roadmap.svg`：960×540 深色矢量图，L0→L5 六阶段横向阶梯 + 每阶段课数与通关产出 + 底部「25 课主线 · 10–12 周 · 零基础起步」。沿用 `svg_wrap` 配色与字体。

- [ ] **Step 2: 重写 `docs/index.md` 与 `README.md` 首屏**

`docs/index.md`：hero 图换 `curriculum-roadmap.svg`，text 改为「零基础到独立分析：25 课开源金融理财与投资系统课」，按钮为「从 L0 第 1 课开始」「学习路线」「六合一计算器」；features 六项改为分层课程、随课自测与作业、随读随测计算器、真实案例解剖、自动双温度计、可分享学习卡；正文「按投资流派快速直达」改为「六阶段课程地图」+「已有基础？按流派直达」折叠块。
`README.md`：首屏为定位 + 适合/不适合谁 + 25 课路线图 + 从 L0 第 1 课开始 + 徽章；原「5 个硬核真相」移到「进阶层预览」小节；「完整目录」改为按阶段折叠并标出主线/深挖/案例；保留宏观看板自动块（`AUTO-MACRO:START/END` 原样不动）、CLI 说明、本地运行、Roadmap、免责声明；Roadmap 增加 v2.0 课程化条目。
`README.en.md`：同步首屏定位与 25-lesson curriculum 概述。

- [ ] **Step 3: 验证首屏与自动块**

Run: `python3 scripts/audit_repo.py && npm run docs:build`
Expected: 全绿；`git diff README.md | grep 'AUTO-MACRO'` 无输出（自动块未被改动）；`docs/index.md` 中路线图链接 `/curriculum-roadmap.svg` 存在。

- [ ] **Step 4: Commit**

```bash
git add docs/public/curriculum-roadmap.svg README.md README.en.md docs/index.md
git commit -m "feat: rewrite landing page and README around the 25-lesson curriculum"
```

---

## Task 7b: 贡献路径与许可双轨

**Files:**
- Create: `CODE-LICENSE` (MIT), `.github/ISSUE_TEMPLATE/learning-log.yml`, `docs/community/分享与分发清单.md`
- Modify: `LICENSE` (仅追加双轨说明，不改原 CC 文本), `CONTRIBUTING.md`, `README.md` (协议段), `.github/ISSUE_TEMPLATE/config.yml`

- [ ] **Step 1: 增加代码 MIT 许可与说明**

`CODE-LICENSE` 写标准 MIT 全文，版权行 `Copyright (c) 2026 Learn Economics Contributors`；`LICENSE` 末尾追加「代码双轨说明」：`scripts/` 与 `.vitepress/theme/` 下源码适用 `CODE-LICENSE`（MIT），其余内容仍适用 CC BY-NC-SA 4.0；`README.md` 协议段同步。

- [ ] **Step 2: 扩展贡献指南与 Issue 模板**

`CONTRIBUTING.md` 增加「零代码贡献路径」：勘误、提交课后作业复盘、认领入门课学习笔记、讨论答疑；列出 `docs/curriculum.json` 与 Lesson Contract 的同步要求（新增课程必须同时更新 manifest、frontmatter、自测、作业、SVG、README 与路线页，由 `audit_repo.py` 校验）。新增 `learning-log.yml` 模板（学习打卡 / 作业展示）；`config.yml` 补 Discussions 链接。

- [ ] **Step 3: 写 `docs/community/分享与分发清单.md`**

列出 GitHub Topics 建议清单、首次发布在掘金/知乎/少数派/V2EX/B站的推广文案骨架（主打「25 课可学完的中文开源金融理财系统课」）、阶段结课时的「学习成果卡 + 一课一图」更新帖模板与每周温度计内容锚点；纯运营文档，不含外链广告。

- [ ] **Step 4: 验证并 Commit**

Run: `python3 scripts/audit_repo.py`
Expected: 全绿；`CODE-LICENSE` 与 `LICENSE` 共存且条款不冲突。

```bash
git add CODE-LICENSE LICENSE CONTRIBUTING.md README.md .github/ISSUE_TEMPLATE/ docs/community/
git commit -m "docs: add dual license, contribution paths and distribution checklist"
```

---

## Task 7c: 最终全量验收

**Files:** 无新增

- [ ] **Step 1: 运行完整验证链**

Run:
```bash
python3 scripts/audit_repo.py
npm run docs:build
python3 -c "import sys; sys.path.insert(0,'scripts'); import curriculum_lib as c; m=c.load_manifest(); e=c.iter_stage_entries(m); paths=[p for _,_,p,_ in e]; assert len(paths)==len(set(paths))==57; print('manifest ok: 57 unique paths')"
```
Expected: 审计输出 `ALL REPO QUALITY AUDITS PASSED!`；VitePress 构建零报错；manifest 断言输出 `manifest ok: 57 unique paths`。

- [ ] **Step 2: 手工走查学习闭环**

检查：首页主按钮直达 `/curriculum/家庭资产负债表与现金流量表`；该页显示 L0 主线第 1/25 课与学习目标；自测 `<details>` 可展开；作业含可交付物；底部进度条显示 `1/25` 与下一课；`docs/学习路线.md` 六阶段与 manifest 一致；学习成果卡 PNG 可导出；`docs/宏观数据与周期快照.md` 无自测且 Auto-Macro 块仍可自动更新。

- [ ] **Step 3: Commit（如有收尾修订）**

```bash
git status --short
```
