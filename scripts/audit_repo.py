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
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
import curriculum_lib as curriculum  # noqa: E402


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
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            decoded = urllib.parse.unquote(path_part)
            if decoded.startswith("/"):
                rel = decoded.lstrip("/")
                candidates = [
                    ROOT / "docs" / rel,
                    ROOT / "docs/public" / rel,
                    ROOT / "docs" / f"{rel}.md",
                    ROOT / "docs" / rel / "index.md",
                ]
                ok = any(c.exists() for c in candidates)
            else:
                ok = (md.parent / decoded).resolve().exists()
            if not ok:
                errors.append(f"[Broken link] {md.relative_to(ROOT)} -> {target}")

    print(f"Checked {len(md_files)} markdown files.")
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
    """Validate the curriculum manifest and every existing lesson's contract.

    During the staged rollout the 13 new L0/L1 lesson files are marked pending
    while absent, so `validate_manifest()` tolerates only those missing paths.
    Once all 57 files exist, `pending` is empty and any missing path is a hard
    error. Frontmatter/self-check gaps on existing docs are reported as
    `[Lesson frontmatter]` errors until Tasks 5a/5b/6a/6b fill them in.
    """
    manifest = curriculum.load_manifest()
    paths = curriculum.ordered_paths(manifest)
    mainline = {
        path
        for _stage, kind, path, _order in curriculum.iter_stage_entries(manifest)
        if kind == "mainline"
    }
    missing = {path for path in paths if not (curriculum.ROOT / path).is_file()}
    pending = sorted(missing & curriculum.pending_new_lessons(manifest))
    errors = curriculum.validate_manifest(manifest, allow_pending=bool(pending))

    contract_errors: list[str] = []
    for path in paths:
        if path in missing:
            continue
        contract_errors.extend(
            curriculum.validate_lesson_frontmatter(path, is_mainline=path in mainline)
        )
    print(
        f"[Curriculum] {len(paths)} manifest paths ({len(mainline)} mainline), "
        f"{len(pending)} pending new lessons, "
        f"{len(paths) - len(missing)} existing docs checked."
    )
    return errors + contract_errors


def main() -> int:
    errors = (
        check_markdown_links_and_math()
        + check_scripts_and_ebook()
        + check_curriculum()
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
