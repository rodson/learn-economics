<div align="center">

# Learn Economics

**A 25-Lesson Open-Source Personal Finance & Investing Curriculum: From Zero Baseline to Independent Analysis in 10–12 Weeks**

*25 structured mainline lessons (L0 → L5, each with a 3-minute self-check + homework) + 26 topic deep dives + 6 real-world case studies + weekly US/China macro dashboard + 6-in-1 calculators + Python quant CLIs. No stock picks · No paid groups · Not investment advice.*

[中文主文档 (Chinese README)](./README.md) · [🚀 Start L0 Lesson 1](https://rodson.github.io/learn-economics/curriculum/%E5%AE%B6%E5%BA%AD%E8%B5%84%E4%BA%A7%E8%B4%9F%E5%80%BA%E8%A1%A8%E4%B8%8E%E7%8E%B0%E9%87%91%E6%B5%81%E9%87%8F%E8%A1%A8) · [📖 Learning Roadmap](./docs/学习路线.md) · [🧮 6-in-1 Interactive Calculators](https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8) · [📥 EPUB / PDF Releases](https://github.com/rodson/learn-economics/releases)

[![25-Lesson Curriculum](https://img.shields.io/badge/25%20Lessons-L0%20%E2%86%92%20L5%20Curriculum-059669?style=for-the-badge&logo=vitepress&logoColor=white)](./docs/学习路线.md)
[![Online Docs](https://img.shields.io/badge/Docs-GitHub%20Pages-059669?style=for-the-badge&logo=vitepress&logoColor=white)](https://rodson.github.io/learn-economics/)
[![Calculators](https://img.shields.io/badge/Tools-6--in--1%20Calculators-2563eb?style=for-the-badge&logo=googleanalytics&logoColor=white)](https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8)
[![Auto Macro](https://img.shields.io/badge/Dashboard-US%20%2B%20China%20Weekly-0284c7?style=for-the-badge&logo=githubactions&logoColor=white)](./docs/宏观数据与周期快照.md)
[![GitHub Stars](https://img.shields.io/github/stars/rodson/learn-economics?style=for-the-badge&color=f59e0b)](https://github.com/rodson/learn-economics/stargazers)
[![License](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-64748b?style=for-the-badge)](./LICENSE)

![Learn Economics 25-Lesson Six-Stage Curriculum Roadmap](./docs/public/curriculum-roadmap.svg)

</div>

---

> **Language Note**: All 25 mainline lessons, 26 topic deep dives, 6 case studies, and interactive widgets are written in **Simplified Chinese**, specifically tailored to global macroeconomics and **China A-Share / Hong Kong Stock Connect** market mechanics.

## 25-Lesson Curriculum at a Glance

| Stage | Focus | Mainline | Capstone Outcome |
| :--- | :--- | :---: | :--- |
| **L0** | Financial Foundations | 6 · ~2 weeks | Map household balance sheet & cash flow, build emergency buffer and goal-based accounts |
| **L1** | Investing Essentials | 7 · ~2–3 weeks | Understand stocks, funds, bonds & valuation; make your first complete investment decision |
| **L2** | Company & Fundamentals | 4 · ~2 weeks | Business models, financial red-flag screening & margin of safety |
| **L3** | Macro, Cycles & Asset Classes | 2 · ~2 weeks | US/China dual engines, credit cycles & live macro dashboard |
| **L4** | A/H Market Practice | 3 · ~2 weeks | Local rules, traps & differentiated playbooks |
| **L5** | Portfolio, Discipline & Behavior | 3 · ~2 weeks | Sell rules, leverage limits, personal IPS & annual attribution |

> **6 + 7 + 4 + 2 + 3 + 3 = 25 mainline lessons**, ~10–12 weeks end to end. Every lesson includes learning objectives, a 3-minute self-check and homework; the 26 deep dives and 6 real-world cases are optional expansions and do not count toward completion. Progress is stored locally in your browser with an exportable learning card PNG. See the [full Chinese lesson roadmap](./docs/学习路线.md), [glossary](./docs/术语表.md), and [beginner FAQ](./docs/新手FAQ.md).

## What's Inside?

| Module | Highlights | Entry Point |
| :--- | :--- | :--- |
| **25 Mainline Lessons + 26 Deep Dives + 6 Case Studies** | A staged L0 → L5 curriculum from household cash flow, emergency funds and compounding through company analysis, macro cycles, A/H market mechanics and portfolio discipline — each mainline lesson with self-checks, homework and a verifiable capstone | [Full Chinese TOC](./README.md) · [Learning Roadmap](./docs/学习路线.md) |
| **US + China Live Macro Dashboard** | Weekly GitHub Actions sync pulling **FRED** (Fed Funds, 2Y/10Y/30Y UST, 10Y TIPS, WALCL Net Liquidity, HY Spread, USD/CNY) + **China 10Y CGB**, **CSI 300 ERP**, and **Hang Seng AH Premium** | [`update-macro-snapshot.py`](./scripts/update-macro-snapshot.py) |
| **6-in-1 Interactive Calculators** | Reverse DCF, Margin Call & Volatility Drag, HK Stock Connect 20%/28% Dividend Tax, Risk-Based Position Sizing & Half-Kelly, 8-Point Annual Report Red-Flag Screener, and Convertible Bond Double-Low / Call-Redemption Calculator — with 1-click **Markdown Copy** & **PNG Card Export** | [Online Toolbox](https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8) |
| **6 Real-World Case Studies** | Forensic dissections using real annual reports & historical valuations: Kangmei/Kangde Xin fraud, 2021 core-asset bubble & solar overcapacity, A/H after-tax dividend stocks, Bank PB-ROE & NPL traps, Convertible Bond defaults, and Pre-Profit Biotech/Hard-Tech valuation | [`docs/cases/`](./docs/cases/) |
| **Zero-Dependency Python Quant CLIs** | Runnable scripts with offline `--demo` datasets & optional AkShare live data: 8-point financial red-flag CLI, 2,000-path Monte Carlo leverage & ERP backtester, and A/H after-tax dividend scanner | [`scripts/quant/README.md`](./scripts/quant/README.md) |
| **Templates & Auto-Built E-Books** | Personal IPS charter, single-page stock thesis card, CSV attribution journal, plus GitHub Actions EPUB (MathML) & XeLaTeX PDF releases | [Releases](https://github.com/rodson/learn-economics/releases) |

## Quickstart

```bash
# Run the local VitePress docs & 6-in-1 calculators
npm ci && npm run docs:dev

# Run zero-dependency Python research CLIs (offline demo datasets)
python3 scripts/quant/financial_redflag_cli.py --demo
python3 scripts/quant/backtest_leverage_and_erp.py
python3 scripts/quant/ah_dividend_scanner.py --demo

# Run the repository CI quality audit (links, MathJax checks, ebook assembly)
python3 scripts/audit_repo.py
```

## License & Disclaimer

Licensed under **[CC BY-NC-SA 4.0](./LICENSE)** for all editorial content, formulas, charts and case studies; the code under `scripts/` and `.vitepress/theme/` is additionally available under **[MIT](./CODE-LICENSE)**. All content, formulas, tools, and scripts are strictly for educational and research purposes and do not constitute investment advice.
