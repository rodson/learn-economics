# 参与贡献指南（Contributing）

感谢你关注并希望一起完善 **Learn Economics**！本仓库致力于打造一套**不喊单、不画饼、经得起数学推演与实盘检验**的开源经济学与投资操作系统。

## 你可以如何贡献

1. **数据与公式勘误**：发现某篇笔记中的历史年份、税率/交易规则、公式推导或外链有误，直接提 PR 或使用「内容勘误 Issue 模板」反馈。
2. **补充真实历史案例**：使用本库的《年报排雷指南》《反向估值》《股票核心假设监控卡片》复盘一家经典历史公司或一轮行业周期，欢迎通过 PR 或 Discussions 投稿。
3. **增强交互工具与数据看板**：
   - 计算器源码位于 `.vitepress/theme/components/InvestCalculators.vue`
   - 自动宏观看板脚本位于 `scripts/update-macro-snapshot.py`
4. **本地预览与文档构建**：
   ```bash
   npm install
   npm run docs:dev     # 本地预览文档站与交互计算器
   npm run docs:build   # 验证生产构建零报错
   ```

## 文档编写与提交规范

- **目录结构**：所有知识库文章放在 `docs/` 目录；工具页在 `docs/tools/`；实战模板在 `docs/templates/`。
- **命名一致**：保持「文件名 = 文章一级标题 = 目录标题」一致，文件名不含空格。
- **同步配置**：如新增文章，请同步更新：
  1. `README.md` 中的完整目录编号与链接（指向 `./docs/<文件名>.md`）
  2. `.vitepress/config.mts` 中的侧边栏配置
- **电子书校验**：运行 `python3 scripts/build-ebook.py` 确认章节汇总无报错。
- **内容边界**：本仓库坚持方法论与历史复盘导向，**不接受任何荐股、带单、收费群引流或广告链接**。
