#!/usr/bin/env python3
"""Assemble all ordered notes, real-world case studies, and actionable templates
into a clean single manuscript for EPUB/PDF export.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
CASES_DIR = DOCS_DIR / "cases"
TEMPLATES_DIR = DOCS_DIR / "templates"
DIST = ROOT / "dist"
README = ROOT / "README.md"

ONLINE_CALC_URL = "https://rodson.github.io/learn-economics/tools/%E6%8A%95%E8%B5%84%E8%AE%A1%E7%AE%97%E5%99%A8"


def extract_ordered_notes(readme_text: str) -> list[Path]:
    """Read numbered markdown links in README.md to preserve exact curriculum order."""
    matches = re.findall(r"^\s*\d+\.\s+\[[^\]]+\]\(\./((?:docs/)?[^)#]+\.md)(?:#[^)]+)?\)", readme_text, re.M)
    seen: set[Path] = set()
    ordered: list[Path] = []
    for rel in matches:
        candidate = ROOT / rel
        if not candidate.exists():
            candidate = DOCS_DIR / Path(rel).name
        if candidate.exists() and candidate not in seen:
            seen.add(candidate)
            ordered.append(candidate)
    return ordered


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
    # Convert internal markdown links (with optional anchors) to Chinese book-title references
    text = re.sub(r"\[([^\]]+)\]\((?:\./|\.\./)[^)]+\.md(?:#[^)]+)?\)", r"《\1》", text)
    text = re.sub(r"<br\s*/?>", "；", text, flags=re.I)
    # Strip supplementary-plane emoji glyphs that XeLaTeX default CJK fonts cannot render
    text = re.sub(f"[{chr(0x10000)}-{chr(0x10FFFF)}]", "", text)
    return text


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    readme_text = README.read_text(encoding="utf-8")
    notes = extract_ordered_notes(readme_text)
    if not notes:
        raise RuntimeError("No ordered markdown notes found in README.md")

    cases = sorted(CASES_DIR.glob("*.md")) if CASES_DIR.exists() else []
    templates = sorted(TEMPLATES_DIR.glob("*.md")) if TEMPLATES_DIR.exists() else []

    parts = [
        "# 前言与使用说明\n\n"
        "本电子书自动汇总自开源项目 **Learn Economics**（https://github.com/rodson/learn-economics），"
        f"共收录 **{len(notes)} 篇**系统化宏观经济与 A 股/港股投资方法论、"
        f"**{len(cases)} 篇**真实公司与周期实战解剖，以及 **{len(templates)} 份**可打印/复用的实战模板。\n\n"
        f"- **在线文档站与五合一交互计算器**：https://rodson.github.io/learn-economics/\n"
        "- **协议说明**：基于 CC BY-NC-SA 4.0 协议开源共享。文中所有数据与案例仅作学习参考，不构成任何投资建议。\n"
    ]

    for idx, note_path in enumerate(notes, start=1):
        raw = note_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        cleaned = re.sub(r"^#\s+", f"# {idx}. ", cleaned, count=1)
        parts.append(cleaned)

    for idx, case_path in enumerate(cases, start=1):
        raw = case_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        cleaned = re.sub(r"^#\s+", f"# 实战解剖 {idx}：", cleaned, count=1)
        parts.append(cleaned)

    for idx, tmpl_path in enumerate(templates, start=1):
        raw = tmpl_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        cleaned = re.sub(r"^#\s+", f"# 附录模板 {idx}：", cleaned, count=1)
        parts.append(cleaned)

    manuscript = "\n\n\\newpage\n\n".join(parts) + "\n"
    out_path = DIST / "manuscript.md"
    out_path.write_text(manuscript, encoding="utf-8")
    print(
        f"Assembled {len(notes)} notes + {len(cases)} cases + {len(templates)} templates "
        f"into {out_path} ({len(manuscript):,} chars)"
    )


if __name__ == "__main__":
    main()
