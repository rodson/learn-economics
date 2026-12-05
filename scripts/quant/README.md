# 程序员投研脚本工具箱（Quant & Research CLI）

> 所有脚本均采用 **Python 3 标准库零依赖开箱即用**（默认 `--demo` 模式可直接离线复现全库核心结论与经典历史案例）；如需拉取最新 A 股/港股实时行情与财报，可选安装 `pip install akshare`。

| 脚本 | 解决什么痛点 | 快速运行命令 |
| :--- | :--- | :--- |
| **[`financial_redflag_cli.py`](./financial_redflag_cli.py)** | **A 股年报八大排雷 CLI**：内置贵州茅台 / 康美药业 / 康得新真实历史年报样本，支持 `--code` 实时体检与 `--markdown` 导出 | `python3 scripts/quant/financial_redflag_cli.py --demo` |
| **[`backtest_leverage_and_erp.py`](./backtest_leverage_and_erp.py)** | **核心定律可复现实验**：2,000 次蒙特卡洛验证 `½σ²` 杠杆磨损与 130% 强平率 + 10 年牛熊 ERP 动态仓位回测（可导出 SVG） | `python3 scripts/quant/backtest_leverage_and_erp.py` |
| **[`ah_dividend_scanner.py`](./ah_dividend_scanner.py)** | **A/H 税后股息扫描器**：自动扣除港股通 20%/28% 红利税，按真实税后股息差排序，一眼避开「名义高息坑」 | `python3 scripts/quant/ah_dividend_scanner.py --demo` |

## 进阶用法

```bash
# 1. 输出 Markdown 体检报告（可直接粘贴进 Obsidian / Notion / GitHub Discussions）
python3 scripts/quant/financial_redflag_cli.py --demo --markdown

# 2. 重新生成「ERP 动态仓位 vs 杠杆强平」对比 SVG 图表
python3 scripts/quant/backtest_leverage_and_erp.py --svg-out docs/assets/diagrams/leverage-erp-sim.svg

# 3. 安装 akshare 后联网拉取单只 A 股或实时 A/H 比价
pip install akshare
python3 scripts/quant/financial_redflag_cli.py --code 600519
python3 scripts/quant/ah_dividend_scanner.py --live --fx 0.92
```

> **免责声明**：本目录所有脚本、回测与模拟结果仅用于经济学与金融投资学习验证，不构成任何证券投资建议。
