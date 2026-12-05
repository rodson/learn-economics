# 参与贡献指南（Contributing）

感谢你关注并希望一起完善 **Learn Economics**！本仓库致力于打造一套**不喊单、不画饼、经得起数学推演与实盘检验**的开源经济学与投资操作系统。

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

## 文档编写与提交规范

- **目录结构**：
  - `docs/`：常青方法论与实时快照
  - `docs/cases/`：真实公司与周期实战解剖
  - `docs/tools/`：交互计算器总入口
  - `docs/templates/`：可打印/可复制的实战模板与 CSV
  - `docs/assets/diagrams/`：统一深色主题的高清矢量 SVG 信息图
- **命名与 SEO Frontmatter**：保持「文件名 = 文章一级标题 = 目录标题」一致，文件名不含空格；建议在文件顶部配置简明 `description` frontmatter（电子书构建脚本会自动剥离）。
- **同步配置**：如新增文章或实战解剖，请同步更新：
  1. `README.md` 与 `README.en.md` 中的目录链接
  2. `.vitepress/config.mts` 中的导航/侧边栏配置
- **内容边界**：本仓库坚持方法论、数学推演与历史复盘导向，**不接受任何荐股、带单、收费群引流或广告链接**。
