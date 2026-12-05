<div align="center">

# Learn Economics

**An Open-Source Macroeconomics & China A-Share / HK Equity Investing Operating System for Rational Investors & Engineers**

[中文主文档 (Chinese README)](./README.md) · [📖 Live Docs (VitePress)](https://rodson.github.io/learn-economics/) · [🧮 6-in-1 Interactive Calculators](https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8) · [📥 EPUB / PDF Releases](https://github.com/rodson/learn-economics/releases)

[![Online Docs](https://img.shields.io/badge/Docs-GitHub%20Pages-059669?style=for-the-badge&logo=vitepress&logoColor=white)](https://rodson.github.io/learn-economics/)
[![Calculators](https://img.shields.io/badge/Tools-6--in--1%20Calculators-2563eb?style=for-the-badge&logo=googleanalytics&logoColor=white)](https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8)
[![Auto Macro](https://img.shields.io/badge/Dashboard-US%20%2B%20China%20Weekly-0284c7?style=for-the-badge&logo=githubactions&logoColor=white)](./docs/宏观数据与周期快照.md)
[![GitHub Stars](https://img.shields.io/github/stars/rodson/learn-economics?style=for-the-badge&color=f59e0b)](https://github.com/rodson/learn-economics/stargazers)
[![License](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-64748b?style=for-the-badge)](./LICENSE)

</div>

---

> **Language Note**: All 38 handbook articles, 6 case studies, and interactive widgets are written in **Simplified Chinese**, specifically tailored to global macroeconomics and **China A-Share / Hong Kong Stock Connect** market mechanics.

## What's Inside?

| Module | Highlights | Entry Point |
| :--- | :--- | :--- |
| **37 Evergreen Frameworks** | From Fed liquidity plumbing (Reserves / TGA / ON RRP) & China credit cycles to capacity cycles, moats, Reverse DCF, A-share market ecology, HK Stock Connect traps, convertible bonds, futures/options, and behavioral finance | [Full Chinese TOC](./README.md) |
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

Licensed under **[CC BY-NC-SA 4.0](./LICENSE)**. All content, formulas, tools, and scripts are strictly for educational and research purposes and do not constitute investment advice.
