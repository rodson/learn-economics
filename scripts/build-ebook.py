#!/usr/bin/env python3
"""Assemble all ordered notes from README.md into a single manuscript for EPUB/PDF export."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
DIST = ROOT / "dist"
README = ROOT / "README.md"


def extract_ordered_notes(readme_text: str) -> list[Path]:
    """Read numbered markdown links in README.md to preserve exact curriculum order."""
    matches = re.findall(r"^\d+\.\s+\[[^\]]+\]\(\./((?:docs/)?[^)]+\.md)\)", readme_text, re.M)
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


def normalize_content(content: str) -> str:
    """Clean internal links, inline <br> tags, SVG charts, and emoji glyphs for EPUB/XeLaTeX PDF."""
    # Remove HTML auto-update comments
    text = re.sub(r"<!--\s*AUTO-MACRO:(?:START|END)\s*-->", "", content)
    # Remove SVG image embeds (XeLaTeX cannot embed raw SVG without external converters)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\.svg\)", "", text)
    # Convert internal markdown links to Chinese book-title references
    text = re.sub(r"\[([^\]]+)\]\(\./[^)]+\.md\)", r"《\1》", text)
    text = re.sub(r"\[([^\]]+)\]\(\.\./[^)]+\.md\)", r"《\1》", text)
    text = re.sub(r"<br\s*/?>", "；", text, flags=re.I)
    text = re.sub(r"[\U00010000-\U00010ffff]", "", text)
    return text


def main() -> None:
    DIST.mkdir(parents=True, exist_ok=True)
    readme_text = README.read_text(encoding="utf-8")
    notes = extract_ordered_notes(readme_text)

    if not notes:
        raise RuntimeError("No ordered markdown notes found in README.md")

    parts = [
        "# 前言与使用说明\n\n"
        "本电子书自动汇总自开源项目 **Learn Economics**（https://github.com/rodson/learn-economics），"
        f"共收录 **{len(notes)} 篇**系统化宏观经济与 A 股/港股投资学习笔记。\n\n"
        "> 协议说明：基于 CC BY-NC-SA 4.0 协议开源共享。文中所有数据与案例仅作学习参考，不构成任何投资建议。\n"
    ]

    for idx, note_path in enumerate(notes, start=1):
        raw = note_path.read_text(encoding="utf-8").strip()
        cleaned = normalize_content(raw)
        # Prefix chapter number onto top-level H1
        cleaned = re.sub(r"^#\s+", f"# {idx}. ", cleaned, count=1)
        parts.append(cleaned)

    manuscript = "\n\n\\newpage\n\n".join(parts) + "\n"
    out_path = DIST / "manuscript.md"
    out_path.write_text(manuscript, encoding="utf-8")
    print(f"Assembled {len(notes)} chapters into {out_path} ({len(manuscript):,} chars)")


if __name__ == "__main__":
    main()
