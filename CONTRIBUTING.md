# 参与贡献

感谢你愿意一起完善这套文档。本项目是**纯 Markdown 知识文档站**——不会写代码、不装任何依赖也能贡献。

## 先读：内容边界

所有投稿与修改都需要遵守：

- 不荐股、不喊单、不带单、不承诺收益、不放付费群或广告外链；Discussions 不讨论具体标的买卖点。
- 公式、算例与阈值要能被复算；阈值一律注明是**经验区间或教学算例**，不写成最优参数。
- 引用数据、税率、交易规则须给一手信源（交易所公告 / FOMC 声明 / FRED / 统计局 / 巨潮 / SEC EDGAR 等）。
- [宏观数据与周期快照](./docs/宏观数据与周期快照.md) 是**明确标注数据期的静态快照**，不要用新数据局部替换其中的数值或口径。

## 四条零门槛路径

| 路径 | 怎么做 | 入口 |
| :--- | :--- | :--- |
| **1. 勘误** | 发现历史年份、税率/交易规则、公式算例、交叉链接或错别字有误，指出原文位置并附权威来源 | [内容勘误 Issue 模板](https://github.com/rodson/learn-economics/issues/new/choose)，或直接提 PR；每篇文末也有「在 GitHub 上纠错」链接 |
| **2. 补充真实案例** | 用《年报快速阅读与财务排雷指南》《股票估值方法与安全边际》等框架复盘一家经典历史公司或一轮行业周期，投稿到 `docs/cases/` | [案例 / 专题建议 Issue 模板](https://github.com/rodson/learn-economics/issues/new/choose) |
| **3. 补通俗解释** | 以新手视角补术语、常见误区、FAQ 条目或一图读懂 | [术语表](./docs/术语表.md) · [新手FAQ](./docs/新手FAQ.md)，或 Discussions 认领选题避免重复 |
| **4. 讨论答疑** | 回答新手提问、提供可复现的算例或反例、指出某条推导的失效条件 | [Discussions](https://github.com/rodson/learn-economics/discussions) |

## 提交 PR 的最小检查清单

本站的目录、交叉链接与统计数字靠人工同步，新增或改动文章时请逐项确认：

1. 文件名、一级标题与侧栏标题保持一致。
2. 新增文章同步 [`.vitepress/config.mts`](./.vitepress/config.mts) 的 `sidebar`，以及 [阅读顺序](./docs/学习路线.md)。
3. `README.md` / `README.en.md` 中的「67 篇文章」「7 组 68 条目」等统计数字与各组条目数同步更新。
4. 若引入新阈值或口径，同步 [口径与阈值对照表](./docs/口径与阈值对照表.md)；若新增术语，同步 [术语表](./docs/术语表.md)。
5. 配套图解放 `docs/assets/diagrams/` 并在正文引用；图片用相对路径。
6. 本地验证构建通过（只需 Node）：
   ```bash
   npm ci
   npm run docs:build
   ```
7. 文末保留「一手信源与官方数据入口」小节（若为方法论长文），与免责声明口径一致。

## 反馈与更新

- **内容勘误 / 专题建议**：[Issues](https://github.com/rodson/learn-economics/issues)
- **读书笔记 / 答疑 / 选题认领**：[Discussions](https://github.com/rodson/learn-economics/discussions)
- 项目没有邮件列表或社群；[⭐ Star](https://github.com/rodson/learn-economics/stargazers) / Watch 是唯一的更新通知渠道。

内容按 [CC BY-NC-SA 4.0](./LICENSE) 共享，仅用于学习研究，不构成投资建议。
