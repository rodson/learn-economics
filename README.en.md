# Learn Economics

**An open-source, Simplified-Chinese knowledge base for investing: 67 articles, 7 topics, 45 diagrams and 6 real-world case studies, built around one reproducible pricing chain — from central-bank policy and global liquidity to valuation, A/H-share market mechanics and portfolio discipline.**

[中文 README](./README.md) · [Read online](https://rodson.github.io/learn-economics/) · [EPUB / PDF](https://github.com/rodson/learn-economics/releases) · [Contributing](./CONTRIBUTING.md)

> **Language note**: All articles, diagrams, case studies and templates are written in **Simplified Chinese** and tailored to global macroeconomics plus China A-share / Hong Kong Stock Connect market rules. This page is a short orientation for non-Chinese readers; the content itself is not translated.

## What this is

Most investing material is either a macro textbook with no link to actual prices, or a collection of trading tips with no model behind them. This project tries to connect the two with a single chain:

```
policy rate · inflation · credit  →  r_f + ERP  →  discount rate (denominator)
revenue · ROIC · reinvestment     →  earnings     (numerator)
consensus gap                     →  price path    (expectation diff)
position · liability · friction   →  geometric compounding
```

The spine is [资产定价总纲 (Pricing Framework)](./docs/资产定价总纲.md). Macro, fundamentals, technical analysis and portfolio construction each occupy one layer of the chain; they are not additive "indicator votes". Every layer states its failure conditions, and numeric examples are worked through by hand so a reader can recompute them.

## What's inside

| Section | Articles | Start here |
| :--- | :---: | :--- |
| 1 · Investing fundamentals | 8 | [股票与股权的本质](./docs/curriculum/股票与股权的本质.md) |
| 2 · Company & fundamentals | 7 | [股票涨跌的底层原理](./docs/股票涨跌的底层原理.md) |
| 3 · Macro, cycles & asset classes | 18 | [美联储利率政策与美债收益率](./docs/美联储利率政策与美债收益率.md) |
| 4 · A/H market practice | 6 | [A股市场生态、资金结构与风格轮动框架](./docs/A股市场生态、资金结构与风格轮动框架.md) |
| 5 · Portfolio, discipline & behavior | 14 | [卖出艺术、持仓跟踪与动态换股框架](./docs/卖出艺术、持仓跟踪与动态换股框架.md) |
| 6 · Real-world case studies | 6 | [康美药业与康得新财务排雷复盘](./docs/cases/康美药业与康得新财务排雷复盘.md) |
| 7 · Framework, indexes & templates | 9 | [资产定价总纲](./docs/资产定价总纲.md) |

Useful entry points: [reading order](./docs/学习路线.md), [full-chain worked example](./docs/完整投资决策全链条算例.md), [numerical conventions & thresholds](./docs/口径与阈值对照表.md), [glossary](./docs/术语表.md), [FAQ](./docs/新手FAQ.md). Three reusable templates (an IPS charter, a thesis-monitoring card and a CSV attribution journal) live in [`docs/templates/`](./docs/templates/) and [`docs/public/templates/`](./docs/public/templates/).

## What it deliberately isn't

No stock picks, no signal calls, no paid groups, no return promises, no affiliate links. Primary sources are cited at the end of each article (FRED, Federal Reserve, ChinaBond, NBS, CNINFO, SEC EDGAR, Damodaran datasets). The macro data page is an explicitly dated static snapshot and does not auto-update. All thresholds are empirical ranges or teaching examples, not optimized parameters.

## Contributing

Errata, rule changes, case-study submissions, glossary/FAQ improvements and Discussions Q&A are all welcome — no code or dependencies required. See [CONTRIBUTING.md](./CONTRIBUTING.md) (in Chinese) and the issue templates. If this project saves you time, a [⭐ Star](https://github.com/rodson/learn-economics/stargazers) is the only notification channel it has.

## License & disclaimer

Editorial content is shared under [CC BY-NC-SA 4.0](./LICENSE). Articles, worked examples and data are for learning and research only and **do not constitute investment advice**.
