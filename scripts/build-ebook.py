#!/usr/bin/env python3
"""Assemble all ordered notes, real-world case studies, and actionable templates
into a clean single manuscript for EPUB/PDF export.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = ROOT / "docs" / "templates"
DIST = ROOT / "dist"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
from curriculum_lib import (
    iter_stage_entries,
    load_manifest,
    ordered_paths,
    pending_new_lessons,
)  # noqa: E402

ONLINE_CALC_URL = "https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8"
ONLINE_ROADMAP_URL = "https://rodson.github.io/learn-economics/%E5%AD%A6%E4%B9%A0%E8%B7%AF%E7%BA%BF"


def strip_frontmatter(content: str) -> str:
    """Strip optional YAML frontmatter so EPUB/PDF chapter headings stay clean."""
    if content.startswith("---\n"):
        end = content.find("\n---\n", 4)
        if end != -1:
            return content[end + 5 :].lstrip()
    return content


def normalize_content(content: str) -> str:
    """Clean frontmatter, Vue components, internal links, inline <br> tags, SVG charts, and emoji glyphs for EPUB/XeLaTeX PDF."""
    text = strip_frontmatter(content)
    text = re.sub(r"<!--\s*AUTO-MACRO:(?:START|END)\s*-->", "", text)
    # Replace embedded Vue interactive calculators with an ebook-friendly pointer
    text = re.sub(
        r"<InvestCalculators[^>]*/>",
        f"> **交互式计算器提示**：在线文档站此处内置了实时交互计算器，支持一键测算与导出体检卡片，请访问 {ONLINE_CALC_URL}",
        text,
    )
    # Replace SVG image embeds (XeLaTeX cannot embed raw SVG without external converters)
    text = re.sub(
        r"!\[([^\]]*)\]\([^)]+\.svg\)",
        r"> *［图表：\1（高清矢量图请访问在线阅读站查看）］*",
        text,
    )
    # Convert internal markdown links (relative and VitePress root-relative) to Chinese book-title references
    text = re.sub(r"\[([^\]]+)\]\((?:\./|\.\./)[^)]+\.md(?:#[^)]+)?\)", r"《\1》", text)
    text = re.sub(r"\[([^\]]+)\]\(/(?!learn-economics)[^)]+\)", r"《\1》", text)
    text = re.sub(r"<br\s*/?>", "；", text, flags=re.I)
    # Strip supplementary-plane emoji glyphs that XeLaTeX default CJK fonts cannot render
    text = re.sub(f"[{chr(0x10000)}-{chr(0x10FFFF)}]", "", text)
    return text


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    manifest = load_manifest()
    ordered = ordered_paths(manifest)
    counts = Counter(kind for _stage, kind, _path, _order in iter_stage_entries(manifest))
    mainline_end = counts["mainline"]
    deep_end = mainline_end + counts["deepDives"]
    templates = sorted(TEMPLATES_DIR.glob("*.md")) if TEMPLATES_DIR.exists() else []

    parts = [
        "# 前言与使用说明\n\n"
        "本电子书自动汇总自开源项目 **Learn Economics**（https://github.com/rodson/learn-economics），"
        "按课程清单 `docs/curriculum.json` 的顺序编排，共收录 "
        f"**{counts['mainline']} 课**系统主线课、**{counts['deepDives']} 篇**专题深挖、"
        f"**{counts['cases']} 篇**真实公司与周期实战解剖，以及 **{len(templates)} 份**可打印/复用的实战模板。\n\n"
        "全书按以下顺序阅读：\n\n"
        f"- **第一部分 系统主线课（{counts['mainline']} 课，按 L0→L5 顺序学完，第 1–{mainline_end} 章）**："
        "L0 理财地基 → L1 投资入门 → L2 公司分析与基本面 → L3 宏观、周期与大类资产 → "
        "L4 A/H 市场实战 → L5 组合、交易纪律与行为金融。建议用 **10–12 周**走完这条学习路径，"
        "每周 2–3 课，逐课完成自测与课后作业。\n"
        f"- **第二部分 专题深挖（{counts['deepDives']} 篇，第 {mainline_end + 1}–{deep_end} 章）**："
        "围绕宏观机制、行业周期、技术分析工具与实战选型按需查阅。\n"
        f"- **第三部分 实战解剖（{counts['cases']} 篇，第 {deep_end + 1}–{len(ordered)} 章）**："
        "真实公司与周期复盘，把主线方法论落到具体财报与估值算例。\n"
        "- **附录模板**：个人投资宪章（IPS）、股票核心假设监控卡片等可打印复用表单。\n"
        f"- **在线学习路线页（10–12 周学习路径）**：[学习路线]({ONLINE_ROADMAP_URL})\n"
        "- **在线文档站与六合一交互计算器**：https://rodson.github.io/learn-economics/"
        f"（计算器直达：{ONLINE_CALC_URL}）\n"
        "- **协议说明**：基于 CC BY-NC-SA 4.0 协议开源共享。文中所有数据与案例仅作学习参考，不构成任何投资建议。\n"
    ]

    pending = pending_new_lessons(manifest)
    missing: list[str] = []
    assembled = 0
    for idx, rel in enumerate(ordered, start=1):
        note_path = ROOT / rel
        if not note_path.is_file():
            if rel not in pending:
                raise FileNotFoundError(f"Unexpected missing manifest path: {rel}")
            missing.append(rel)
            continue
        raw = note_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        cleaned = re.sub(r"^#\s+", f"# {idx}. ", cleaned, count=1)
        parts.append(cleaned)
        assembled += 1

    for idx, tmpl_path in enumerate(templates, start=1):
        raw = tmpl_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        cleaned = re.sub(r"^#\s+", f"# 附录模板 {idx}：", cleaned, count=1)
        parts.append(cleaned)

    if missing:
        print(f"Warning: skipping {len(missing)} pending manifest paths: {', '.join(missing)}")

    manuscript = "\n\n\\newpage\n\n".join(parts) + "\n"
    out_path = DIST / "manuscript.md"
    out_path.write_text(manuscript, encoding="utf-8")
    print(
        f"Assembled {assembled} notes + {len(templates)} templates "
        f"into {out_path} ({len(manuscript):,} chars)"
    )


if __name__ == "__main__":
    main()
