#!/usr/bin/env python3
"""Repository quality gate & CI audit script for Learn Economics.

Checks:
1. Zero broken relative/local links across all Markdown files.
2. Zero unescaped multi-USD `$` MathJax collisions on the same line (ignoring valid LaTeX).
3. Ebook manuscript assembly succeeds cleanly with no leaked Vue tags, broken `\\mathbf`,
   YAML frontmatter leftovers, or supplementary-plane emoji.
4. All Python quant CLI demos & cached macro snapshot builder exit cleanly.
5. Curriculum manifest structure and Lesson Contract compliance.
"""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
SITE_PREFIX = "https://rodson.github.io/learn-economics/"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
import curriculum_lib as curriculum  # noqa: E402


def _resolve_doc_candidates(rel: str) -> list[pathlib.Path]:
    rel = rel.lstrip("/")
    return [
        ROOT / "docs" / rel,
        ROOT / "docs/public" / rel,
        ROOT / "docs" / f"{rel}.md",
        ROOT / "docs" / rel / "index.md",
    ]


def check_markdown_links_and_math() -> list[str]:
    errors: list[str] = []
    md_files = (
        sorted(ROOT.glob("*.md"))
        + sorted((ROOT / "docs").rglob("*.md"))
        + sorted((ROOT / "scripts").rglob("*.md"))
    )
    link_re = re.compile(r"(!?)\[[^\]]*\]\(([^)]+)\)")
    # Detect USD currency literals like $6.74T or $2.91B appearing twice outside code/math
    usd_literal_re = re.compile(r"\$\d[\d.,]*[TBMK]\b")

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        no_code = re.sub(r"```[\s\S]*?```", "", text)
        no_code = re.sub(r"`[^`]+`", "", no_code)

        for lineno, line in enumerate(no_code.splitlines(), 1):
            hits = usd_literal_re.findall(line)
            if len(hits) >= 2:
                errors.append(
                    f"[MathJax USD collision] {md.relative_to(ROOT)}:{lineno}: {hits}"
                )

        for match in link_re.finditer(text):
            target = match.group(2).strip().split()[0]
            if target.startswith(SITE_PREFIX):
                path_part = urllib.parse.unquote(
                    target[len(SITE_PREFIX) :].split("#", 1)[0].split("?", 1)[0]
                )
                if not path_part:
                    continue
                if not any(c.exists() for c in _resolve_doc_candidates(path_part)):
                    errors.append(f"[Broken absolute link] {md.relative_to(ROOT)} -> {target}")
                continue
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            decoded = urllib.parse.unquote(path_part)
            if decoded.startswith("/"):
                ok = any(c.exists() for c in _resolve_doc_candidates(decoded))
            else:
                ok = (md.parent / decoded).resolve().exists()
            if not ok:
                errors.append(f"[Broken link] {md.relative_to(ROOT)} -> {target}")

    print(f"Checked {len(md_files)} markdown files.")
    return errors


def check_details_markdown() -> list[str]:
    """Ensure `<details>` answer bodies are blank-line separated so Markdown parses inside them."""
    errors: list[str] = []
    md_files = sorted((ROOT / "docs").rglob("*.md"))
    blocks = 0
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        for match in re.finditer(r"<details>(.*?)</details>", text, re.S):
            body = match.group(1)
            if "**答案：" not in body:
                continue
            blocks += 1
            if "</summary>\n\n" not in body or not body.endswith("\n\n"):
                errors.append(
                    f"[Details markdown] {md.relative_to(ROOT)}: "
                    "need a blank line after </summary> and before </details>"
                )
    print(f"Checked {blocks} self-test <details> answer blocks.")
    return errors


def check_scripts_and_ebook() -> list[str]:
    errors: list[str] = []
    commands = [
        [sys.executable, "scripts/build-ebook.py"],
        [sys.executable, "scripts/update-macro-snapshot.py", "--from-cache"],
        [sys.executable, "scripts/quant/financial_redflag_cli.py", "--demo"],
        [sys.executable, "scripts/quant/backtest_leverage_and_erp.py", "--no-svg"],
        [sys.executable, "scripts/quant/ah_dividend_scanner.py", "--demo"],
    ]
    for cmd in commands:
        # Fallback if --no-svg isn't supported yet
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if proc.returncode != 0 and "--no-svg" in cmd:
            cmd = [c for c in cmd if c != "--no-svg"]
            proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(
                f"[Command failed] {' '.join(cmd)} (exit {proc.returncode}): {proc.stderr.strip()}"
            )

    manuscript_path = ROOT / "dist/manuscript.md"
    if not manuscript_path.exists():
        errors.append("[Ebook] dist/manuscript.md was not generated.")
    else:
        ms = manuscript_path.read_text(encoding="utf-8")
        if "\\mathb{" in ms:
            errors.append("[Ebook] Found corrupted \\mathb{ sequence in dist/manuscript.md.")
        if "<InvestCalculators" in ms:
            errors.append("[Ebook] Leaked <InvestCalculators> Vue tag in dist/manuscript.md.")
        if re.search(f"[{chr(0x10000)}-{chr(0x10FFFF)}]", ms):
            errors.append("[Ebook] Supplementary-plane emoji leaked into dist/manuscript.md.")
        if re.search(r"^---\n(?:title|description):", ms, re.M):
            errors.append("[Ebook] YAML frontmatter leaked into dist/manuscript.md.")
        print(f"Verified dist/manuscript.md ({len(ms):,} chars).")

    return errors


def check_curriculum() -> list[str]:
    """Validate the curriculum manifest and every existing lesson's contract."""
    manifest = curriculum.load_manifest()
    paths = curriculum.ordered_paths(manifest)
    mainline = {
        path
        for _stage, kind, path, _order in curriculum.iter_stage_entries(manifest)
        if kind == "mainline"
    }
    missing = {path for path in paths if not (curriculum.ROOT / path).is_file()}
    errors = curriculum.validate_manifest(manifest)

    contract_errors: list[str] = []
    for path in paths:
        if path in missing:
            continue
        contract_errors.extend(
            curriculum.validate_lesson_frontmatter(path, is_mainline=path in mainline)
        )
    print(
        f"[Curriculum] {len(paths)} manifest paths ({len(mainline)} mainline), "
        f"{len(paths) - len(missing)} existing docs checked."
    )
    return errors + contract_errors


def check_manifest_readme_consistency() -> list[str]:
    """Ensure manually maintained README stage table matches `docs/curriculum.json`."""
    manifest = curriculum.load_manifest()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    row_re = re.compile(
        r"^\|\s*\*\*(?P<sid>L\d)\*\*\s*\|\s*(?P<title>[^|]+?)\s*\|\s*"
        r"(?P<count>\d+)\s*课[^|]*\|\s*[^|]+\|\s*"
        r"\[第 (?P<order>\d+) 课\]\(\./(?P<path>docs/[^)]+\.md)\)\s*\|$",
        re.M,
    )
    rows = list(row_re.finditer(readme))
    errors: list[str] = []
    prefix = "[README ↔ manifest]"
    if len(rows) != len(manifest["stages"]):
        errors.append(
            f"{prefix} README stage rows ({len(rows)}) != manifest stages ({len(manifest['stages'])})"
        )
        return errors

    cumulative = 0
    for row, stage in zip(rows, manifest["stages"]):
        sid = row.group("sid")
        title = row.group("title")
        count = int(row.group("count"))
        order = int(row.group("order"))
        start_path = row.group("path")
        expected_count = len(stage["mainline"])
        if sid != stage["id"]:
            errors.append(f"{prefix} stage ID {sid} != {stage['id']}")
        if not title.startswith(stage["title"]):
            errors.append(f"{prefix} stage {sid} title {title!r} should start with {stage['title']!r}")
        if count != expected_count:
            errors.append(f"{prefix} stage {sid} README count {count} != manifest {expected_count}")
        if order != cumulative + 1:
            errors.append(f"{prefix} stage {sid} start lesson {order} != {cumulative + 1}")
        if start_path != stage["mainline"][0]:
            errors.append(
                f"{prefix} stage {sid} start path {start_path!r} != {stage['mainline'][0]!r}"
            )
        cumulative += expected_count

    if cumulative != curriculum.EXPECTED_MAINLINE:
        errors.append(f"{prefix} README mainline total {cumulative} != {curriculum.EXPECTED_MAINLINE}")
    print(f"[README ↔ manifest] {len(rows)} stage rows, {cumulative} mainline lessons consistent.")
    return errors


def main() -> int:
    errors = (
        check_markdown_links_and_math()
        + check_details_markdown()
        + check_scripts_and_ebook()
        + check_curriculum()
        + check_manifest_readme_consistency()
    )
    if errors:
        print("\nAudit FAILED:")
        for err in errors:
            print("  -", err)
        return 1
    print("\nALL REPO QUALITY AUDITS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
