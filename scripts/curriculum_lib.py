#!/usr/bin/env python3
"""Shared curriculum manifest loader and validator (Python 3 stdlib only).

`docs/curriculum.json` is the single source of truth for stage structure and
reading order; page frontmatter holds per-lesson display metadata.

Entry tuples yielded by `iter_stage_entries()` are
`(stage_id, kind, path, order)` where `order` is 1-based within a stage+kind.
`ordered_paths()` returns the ebook assembly order: all mainline lessons
(L0 -> L5), then all deepDives, then all cases.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "docs" / "curriculum.json"

STAGE_IDS = ("L0", "L1", "L2", "L3", "L4", "L5")
KIND_ORDER = ("mainline", "deepDives", "cases")
STAGE_STRING_FIELDS = ("title", "subtitle", "duration", "outcome")
STAGE_REQUIRED_FIELDS = ("id",) + STAGE_STRING_FIELDS + KIND_ORDER

EXPECTED_MAINLINE = 25
EXPECTED_DEEP_DIVES = 26
EXPECTED_CASES = 6
EXPECTED_TOTAL_PATHS = 57
VALID_LEVELS = frozenset({"入门", "进阶", "硬核"})
REAL_TIME_DASHBOARD = "docs/宏观数据与周期快照.md"


def load_manifest(path: str | Path | None = None) -> dict[str, Any]:
    """Load `docs/curriculum.json` (or an explicit path) as a dict."""
    target = Path(path) if path is not None else MANIFEST_PATH
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed curriculum manifest JSON in {target}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"Curriculum manifest {target} must be a JSON object")
    return data


def iter_stage_entries(
    manifest: dict[str, Any] | None = None,
) -> Iterator[tuple[str, str, str, int]]:
    """Yield `(stage_id, kind, path, order)` in stage-major order."""
    m = manifest if manifest is not None else load_manifest()
    if not isinstance(m, dict):
        raise ValueError("Curriculum manifest must be a dict")
    for stage in m.get("stages", []):
        if not isinstance(stage, dict):
            continue
        stage_id = str(stage.get("id", ""))
        for kind in KIND_ORDER:
            entries = stage.get(kind)
            if isinstance(entries, list):
                order = 0
                for path in entries:
                    if not isinstance(path, str) or not path:
                        continue
                    order += 1
                    yield stage_id, kind, path, order


def ordered_paths(manifest: dict[str, Any] | None = None) -> list[str]:
    """Return all 57 paths in ebook order: mainline -> deepDives -> cases."""
    m = manifest if manifest is not None else load_manifest()
    if not isinstance(m, dict):
        raise ValueError("Curriculum manifest must be a dict")
    paths: list[str] = []
    for kind in KIND_ORDER:
        for stage in m.get("stages", []):
            entries = stage.get(kind) if isinstance(stage, dict) else None
            if isinstance(entries, list):
                paths.extend(path for path in entries if isinstance(path, str) and path)
    return paths


def pending_new_lessons(manifest: dict[str, Any] | None = None) -> set[str]:
    """Return the 13 new L0/L1 lesson paths under `docs/curriculum/`."""
    m = manifest if manifest is not None else load_manifest()
    return {
        path
        for stage, _kind, path, _order in iter_stage_entries(m)
        if stage in ("L0", "L1") and path.startswith("docs/curriculum/")
    }


def _validate_path_shape(path: Any, label: str, errors: list[str]) -> None:
    if not isinstance(path, str) or not path:
        errors.append(f"[Curriculum manifest] {label}: path must be a non-empty string")
        return
    if not path.startswith("docs/") or not path.endswith(".md"):
        errors.append(f"[Curriculum manifest] {label}: path must start with 'docs/' and end with '.md' ({path})")
    if " " in path:
        errors.append(f"[Curriculum manifest] {label}: path must not contain spaces ({path})")
    if ".." in Path(path).parts:
        errors.append(f"[Curriculum manifest] {label}: path must not contain '..' ({path})")


def validate_manifest(
    manifest: dict[str, Any] | None = None,
) -> list[str]:
    """Validate manifest structure, counts, uniqueness and path existence.

    Every missing path is a hard error; there are no pending/staged paths.
    """
    m = manifest if manifest is not None else load_manifest()
    errors: list[str] = []
    prefix = "[Curriculum manifest]"

    if not isinstance(m, dict):
        return [f"{prefix} manifest must be a JSON object"]
    if m.get("version") != "2.0":
        errors.append(f"{prefix} version must be '2.0' (got {m.get('version')!r})")
    declared_count = m.get("requiredLessonCount")
    if isinstance(declared_count, bool) or not isinstance(declared_count, int):
        errors.append(f"{prefix} requiredLessonCount must be an integer (got {declared_count!r})")

    stages = m.get("stages")
    if not isinstance(stages, list):
        return errors + [f"{prefix} 'stages' must be a list"]
    stage_ids = [s.get("id") if isinstance(s, dict) else None for s in stages]
    if stage_ids != list(STAGE_IDS):
        errors.append(f"{prefix} stage IDs must be exactly {list(STAGE_IDS)} (got {stage_ids})")

    seen: dict[str, str] = {}
    kind_totals = {kind: 0 for kind in KIND_ORDER}

    for stage in stages:
        if not isinstance(stage, dict):
            errors.append(f"{prefix} every stage must be an object")
            continue
        sid = str(stage.get("id", "<unknown>"))
        for field in STAGE_REQUIRED_FIELDS:
            if field not in stage:
                errors.append(f"{prefix} stage {sid}: missing field '{field}'")
        for field in STAGE_STRING_FIELDS:
            value = stage.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{prefix} stage {sid}: '{field}' must be a non-empty string")

        for kind in KIND_ORDER:
            entries = stage.get(kind)
            if not isinstance(entries, list):
                if kind in stage:
                    errors.append(f"{prefix} stage {sid}: '{kind}' must be a list of paths")
                continue
            kind_totals[kind] += len(entries)
            for idx, path in enumerate(entries):
                label = f"stage {sid} {kind}[{idx}]"
                _validate_path_shape(path, label, errors)
                if not isinstance(path, str) or not path:
                    continue
                location = f"{sid}/{kind}"
                if path in seen:
                    errors.append(
                        f"{prefix} duplicate path {path} in {seen[path]} and {location}"
                    )
                else:
                    seen[path] = location
                if path == REAL_TIME_DASHBOARD and kind != "deepDives":
                    errors.append(
                        f"{prefix} {path} (real-time dashboard) must be in deepDives only"
                    )
                if not (ROOT / path).is_file():
                    errors.append(f"{prefix} missing path: {path}")

    if kind_totals["mainline"] != EXPECTED_MAINLINE:
        errors.append(
            f"{prefix} mainline count must be {EXPECTED_MAINLINE} (got {kind_totals['mainline']})"
        )
    if declared_count != kind_totals["mainline"]:
        errors.append(
            f"{prefix} requiredLessonCount ({declared_count!r}) != "
            f"sum(len(mainline)) ({kind_totals['mainline']})"
        )
    if kind_totals["deepDives"] != EXPECTED_DEEP_DIVES:
        errors.append(
            f"{prefix} deepDives count must be {EXPECTED_DEEP_DIVES} (got {kind_totals['deepDives']})"
        )
    if kind_totals["cases"] != EXPECTED_CASES:
        errors.append(f"{prefix} cases count must be {EXPECTED_CASES} (got {kind_totals['cases']})")
    total = sum(kind_totals.values())
    if total != EXPECTED_TOTAL_PATHS:
        errors.append(f"{prefix} total path count must be {EXPECTED_TOTAL_PATHS} (got {total})")
    return errors


def _parse_scalar(raw: str) -> str:
    """Decode a YAML scalar string, stripping optional quotes and trailing comment."""
    text = raw.strip()
    quoted = re.match(r"""^("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')\s*(?:#.*)?$""", text)
    if quoted:
        token = quoted.group(1)
        quote = token[0]
        inner = token[1:-1]
        return inner.replace('\\"', '"') if quote == '"' else inner
    text = re.sub(r"\s+#.*$", "", text).strip()
    return text


def _split_inline_array(inner: str) -> list[str]:
    """Split `[a, "b, c"]` contents on commas outside quotes."""
    items: list[str] = []
    buf: list[str] = []
    quote = ""
    for ch in inner:
        if quote:
            if ch == quote:
                quote = ""
            buf.append(ch)
        elif ch in ('"', "'"):
            quote = ch
            buf.append(ch)
        elif ch == ",":
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        items.append("".join(buf).strip())
    return [item for item in items if item]


def _split_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Return `(parsed_frontmatter, body)` for a Markdown document."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}, text
    data: dict[str, Any] = {}
    list_key: str | None = None
    for line in lines[1:end]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and list_key is not None:
            item = _parse_scalar(stripped[2:])
            if item:
                current = data.get(list_key)
                if isinstance(current, list):
                    current.append(item)
                else:
                    data[list_key] = [item]
            continue
        if ":" not in stripped:
            list_key = None
            continue
        key, _, raw = stripped.partition(":")
        key, raw = key.strip(), raw.strip()
        if not key:
            list_key = None
            continue
        if raw == "":
            data[key] = ""
            list_key = key
        elif raw.startswith("[") and raw.endswith("]"):
            inner = raw[1:-1].strip()
            data[key] = [_parse_scalar(item) for item in _split_inline_array(inner)] if inner else []
            list_key = None
        else:
            data[key] = _parse_scalar(raw)
            list_key = None
    body = "\n".join(lines[end + 1 :])
    return data, body


def parse_frontmatter(text: str) -> dict[str, Any]:
    """Parse a YAML subset from leading `---` frontmatter without PyYAML.

    Supports top-level scalars (quoted or plain, with optional `#` comments),
    inline arrays `[a, b]` and `- ` block arrays. Scalars are returned as
    strings; arrays as `list[str]`.
    """
    return _split_frontmatter(text)[0]


def validate_lesson_frontmatter(
    path: str | Path,
    *,
    is_mainline: bool = False,
    allow_missing_outcomes: bool = False,
) -> list[str]:
    """Validate the Lesson Contract for one document.

    Checks `level`, `minutes`, `prerequisites`, `outcomes` (required for all
    lessons except the real-time dashboard `38.宏观数据与周期快照`), and for
    mainline lessons the `## 3 分钟自测` (with >= 2 `<details>`) and
    `## 课后作业` body blocks.
    """
    given = Path(path)
    target = given if given.is_absolute() else ROOT / given
    rel = str(target.relative_to(ROOT)) if target.is_relative_to(ROOT) else str(given)
    prefix = f"[Lesson frontmatter] {rel}:"
    if not target.is_file():
        return [f"{prefix} missing file"]

    text = target.read_text(encoding="utf-8")
    fm, body = _split_frontmatter(text)
    errors: list[str] = []

    level = fm.get("level")
    if level not in VALID_LEVELS:
        errors.append(f"{prefix} level must be one of {sorted(VALID_LEVELS)} (got {level!r})")

    minutes = fm.get("minutes")
    minutes_ok = isinstance(minutes, int) and not isinstance(minutes, bool) and minutes > 0
    if not minutes_ok and isinstance(minutes, str):
        minutes_ok = minutes.isdigit() and int(minutes) > 0
    if not minutes_ok:
        errors.append(f"{prefix} minutes must be a positive integer (got {minutes!r})")

    prereqs = fm.get("prerequisites")
    if not isinstance(prereqs, list):
        errors.append(f"{prefix} prerequisites must be an array (got {prereqs!r})")

    outcomes = fm.get("outcomes")
    if not (
        allow_missing_outcomes or target.name == Path(REAL_TIME_DASHBOARD).name
    ):
        if not isinstance(outcomes, list) or not outcomes or not all(
            isinstance(item, str) and item.strip() for item in outcomes
        ):
            errors.append(f"{prefix} outcomes must be a non-empty array of strings")

    if is_mainline:
        if not re.search(r"^## 3 分钟自测\s*$", body, re.M):
            errors.append(f"{prefix} mainline lesson missing '## 3 分钟自测'")
        selftest = re.search(r"^## 3 分钟自测\s*$([\s\S]*?)(?=^## |\Z)", body, re.M)
        details_in_selftest = len(re.findall(r"<details\b", selftest.group(1))) if selftest else 0
        if details_in_selftest < 2:
            errors.append(f"{prefix} mainline lesson needs >= 2 <details> blocks in '## 3 分钟自测'")
        if not re.search(r"^## 课后作业\s*$", body, re.M):
            errors.append(f"{prefix} mainline lesson missing '## 课后作业'")
    return errors
