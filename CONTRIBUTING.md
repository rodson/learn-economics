# 参与贡献指南（Contributing）

感谢你关注并希望一起完善 **Learn Economics**！本仓库致力于打造一套**不喊单、不画饼、经得起数学推演与实盘检验**的开源经济学与投资操作系统。

## 零代码贡献路径

不会写代码也完全可以从下面四条路径参与，所有贡献都按同一套质量门禁校验：

| 路径 | 怎么做 | 入口 |
| :--- | :--- | :--- |
| **1. 勘误** | 发现主线课或深挖文章中的历史年份、税率/交易规则、公式算例、自测答案或失效链接，指出原文位置并附权威来源（交易所公告 / FRED / 统计局等）；单处笔误可直接点文档站页尾的「在 GitHub 上纠错或改进本页」提 PR | 「内容勘误 / 规则更新」Issue 模板或直接 PR |
| **2. 提交课后作业复盘** | 完成任意主线课的 `## 课后作业` 后，写下自己的计算过程、结论与卡点；用「学习打卡 / 作业展示」模板提交，欢迎附一课一图或导出的学习成果卡 PNG | `learning-log.yml` Issue 模板 / Discussions |
| **3. 认领入门课学习笔记** | 在 Discussions 认领 L0 / L1 入门课，用新手视角补一版「我怎么理解这一课」的笔记、常见误区或术语解释，经核对后纳入 `docs/术语表.md`、`docs/新手FAQ.md` 或社区精选帖 | Discussions 留言认领，避免重复选题 |
| **4. 讨论答疑** | 在 Discussions 回答新手提问、复核自测题解析、提供可复现的算例或反例；讨论请坚持方法论与数学推演，不讨论具体标的买卖点 | Discussions / `learning-log.yml` 中的问题栏 |

> 所有路径均无需安装依赖；提交前只需确认不违反「内容边界」：不荐股、不喊单、不带单、不放付费群或广告外链、不承诺收益。

## 你可以如何贡献

1. **数据与公式勘误**：发现某篇笔记中的历史年份、税率/交易规则、公式推导或外链有误，直接提 PR 或使用「内容勘误 Issue 模板」反馈。
2. **补充真实历史案例（`docs/cases/`）**：使用本库的《年报排雷指南》《反向估值》《股票核心假设监控卡片》复盘一家经典历史公司或一轮行业周期，欢迎通过 PR 或 Discussions 投稿。
3. **增强交互工具与量化 CLI**：
   - 前端交互计算器源码位于 `.vitepress/theme/components/InvestCalculators.vue`
   - 自动中美双温度计脚本位于 `scripts/update-macro-snapshot.py`
   - 程序员零依赖 CLI 脚本位于 `scripts/quant/`（新增脚本需提供 `--demo` 离线可复现模式）
4. **本地预览与全套质检**：
   ```bash
   # 1. 本地预览文档站与交互计算器
   npm install
   npm run docs:dev

   # 2. 一键跑完 CI 同款质量门禁（断链、公式冲突、电子书组装、Quant CLI 冒烟）
   python3 scripts/audit_repo.py

   # 3. 验证 VitePress 生产构建零报错
   npm run docs:build
   ```

## 课程结构、Lesson Contract 与 manifest 同步清单

`docs/curriculum.json` 是课程结构与阅读顺序的**唯一事实来源**（`version: "2.0"`、`requiredLessonCount: 25`、L0–L5 六阶段各含 `mainline` / `deepDives` / `cases`）；页面 frontmatter 负责单课展示元数据。两者职责分离，新增或调整课程必须**同时**维护。

**Lesson Contract（由 `scripts/curriculum_lib.py` 校验）：**

- 每篇 manifest 内的文档都必须在顶部 YAML frontmatter 提供 `level`（`入门` / `进阶` / `硬核`）、`minutes`（正整数）、`prerequisites`（数组，可为空）、`outcomes`（非空字符串数组；实时看板 `docs/宏观数据与周期快照.md` 除外）；`description` 为推荐字段（SEO 摘要）。
- 每篇 **主线课** 正文必须包含 `## 3 分钟自测`（至少 2 个 `<details>` 折叠答案块）与 `## 课后作业` 两节。
- 文件名不含空格，且与一级标题、目录标题保持一致；实时看板只可放在 `deepDives` 中。

**新增课程的同步清单（逐项打勾后再提 PR）：**

1. 在 `docs/curriculum.json` 对应阶段的 `mainline` / `deepDives` / `cases` 中按顺位登记路径；若新增主线课，同步更新 `requiredLessonCount`。
2. 新建课程文档并满足上述 frontmatter 与自测 / 作业要求（主线课）。
3. 在 `docs/assets/diagrams/` 补一张配套深色主题 SVG 信息图，并在正文引用（保持全库一课一图）。
4. 同步 `README.md` 的阶段目录、课数与总览说明（必要时同步 `README.en.md`）。
5. 同步 `docs/学习路线.md` 的阶段清单与通关产出，并检查 `docs/术语表.md`、`docs/新手FAQ.md` 是否需要补充本课新增概念与常见问题。
6. 如需站内导航或侧边栏单独露出，同步 `.vitepress/config.mts`。
7. 跑全套质检，确认零断链、零 MathJax `$` 冲突与 manifest / Lesson Contract 全绿：
   ```bash
   python3 scripts/audit_repo.py
   npm run docs:build
   ```

## 文档编写与提交规范

- **目录结构**：
  - `docs/`：25 课主线、26 篇专题深挖、6 篇真实案例解剖与实时快照
  - `docs/curriculum/`：L0 / L1 新增主线课
  - `docs/cases/`：真实公司与周期实战解剖
  - `docs/tools/`：交互计算器总入口
  - `docs/templates/`：可打印/可复制的实战模板与 CSV
  - `docs/assets/diagrams/`：统一深色主题的高清矢量 SVG 信息图
  - `docs/community/`：分享与分发运营清单（不进入电子书正文）
- **命名与 SEO Frontmatter**：保持「文件名 = 文章一级标题 = 目录标题」一致，文件名不含空格；建议在文件顶部配置简明 `description` frontmatter（电子书构建脚本会自动剥离）。
- **同步配置**：如新增文章或实战解剖，请同步更新：
  1. `README.md` 与 `README.en.md` 中的目录链接
  2. `.vitepress/config.mts` 中的导航/侧边栏配置
  3. `docs/curriculum.json` 与上文「新增课程的同步清单」
- **内容边界**：本仓库坚持方法论、数学推演与历史复盘导向，**不接受任何荐股、带单、收费群引流或广告链接**。
- **许可归属**：`scripts/` 与 `.vitepress/theme/` 下源码适用 [CODE-LICENSE](./CODE-LICENSE)（MIT），其余内容适用 [LICENSE](./LICENSE)（CC BY-NC-SA 4.0）；提交 PR 即视为同意对应文件范围的许可。社区推广口径见 [分享与分发清单](./docs/community/分享与分发清单.md)。
