#!/usr/bin/env python3
"""OKF v0.2 conformance, manuscript word count, and style NG-expression checker.

Uses only the Python 3 standard library (no external dependencies).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VALID_STATUSES = {"draft", "stable", "deprecated"}
RESERVED_NAMES = {"index.md", "log.md"}
TOP_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+)\s*:(.*)$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
LOG_DATE_RE = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\s*$")
NG_ITEM_RE = re.compile(r"^\s*[-*]\s+`([^`]+)`")


def split_frontmatter(text: str) -> tuple[bool, list[str], str, str | None]:
    """Return (has_fm, fm_lines, body, parse_error)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False, [], text, None

    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            fm_lines = lines[1:idx]
            body = "\n".join(lines[idx + 1 :])
            return True, fm_lines, body, None

    return True, [], "", "Unclosed YAML frontmatter (missing closing '---')."


def parse_top_level_keys(fm_lines: list[str]) -> dict[str, str]:
    """Parse top-level YAML keys and detect whether each has a non-empty value."""
    keys: dict[str, str] = {}
    current_key: str | None = None

    for raw in fm_lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if not raw[0].isspace():
            match = TOP_KEY_RE.match(raw)
            if match:
                key = match.group(1)
                val = match.group(2).strip()
                # Strip inline YAML comments outside quotes (simple heuristic)
                if val and not (val.startswith('"') or val.startswith("'")):
                    val = val.split(" #", 1)[0].strip()
                keys[key] = val.strip('"').strip("'")
                current_key = key
            else:
                current_key = None
        elif current_key is not None and not keys[current_key]:
            # Block value present on indented line
            keys[current_key] = stripped

    return keys


def strip_fenced_code_blocks(text: str) -> str:
    """Remove fenced code blocks so links/headings inside examples are ignored."""
    out: list[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        s = line.lstrip()
        if not in_fence and (s.startswith("```") or s.startswith("~~~")):
            in_fence = True
            fence_char = s[:3]
            continue
        if in_fence and s.startswith(fence_char):
            in_fence = False
            fence_char = ""
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def check_zone_identifiers(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts:
            continue
        if ":Zone.Identifier" in path.name:
            errors.append(f"Junk NTFS stream file found: {path.relative_to(root)}")


def check_okf_bundle(root: Path, errors: list[str], warnings: list[str]) -> int:
    okf_dir = root / "okf"
    if not okf_dir.is_dir():
        errors.append("Missing required OKF bundle directory: okf/")
        return 0

    concept_count = 0
    md_files = sorted(okf_dir.rglob("*.md"))

    # Pre-read index.md contents by directory for registration checks
    index_contents: dict[Path, str] = {}
    for idx_path in okf_dir.rglob("index.md"):
        index_contents[idx_path.parent] = idx_path.read_text(encoding="utf-8")

    for path in md_files:
        rel = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        has_fm, fm_lines, body, fm_err = split_frontmatter(text)

        if fm_err:
            errors.append(f"{rel}: {fm_err}")
            continue

        is_root_index = path == okf_dir / "index.md"
        if path.name == "index.md":
            if is_root_index:
                if has_fm:
                    keys = parse_top_level_keys(fm_lines)
                    extra = set(keys.keys()) - {"okf_version"}
                    if extra:
                        errors.append(
                            f"{rel}: Bundle-root index.md frontmatter only permits 'okf_version', found: {sorted(extra)}"
                        )
            else:
                if has_fm:
                    errors.append(
                        f"{rel}: Nested index.md MUST NOT contain frontmatter (OKF v0.2 §8)."
                    )
            continue

        if path.name == "log.md":
            if has_fm:
                errors.append(f"{rel}: log.md MUST NOT contain frontmatter (OKF v0.2 §3/§9).")
            for line_no, line in enumerate(text.splitlines(), start=1):
                if line.startswith("## ") and not LOG_DATE_RE.match(line):
                    errors.append(
                        f"{rel}:{line_no}: log.md date heading must be '## YYYY-MM-DD', found: {line}"
                    )
            continue

        # Concept document
        concept_count += 1
        if not has_fm:
            errors.append(f"{rel}: Concept document is missing YAML frontmatter (OKF v0.2 §11).")
            continue

        keys = parse_top_level_keys(fm_lines)
        if not keys.get("type"):
            errors.append(f"{rel}: Missing or empty required frontmatter field 'type'.")

        status = keys.get("status")
        if status and status not in VALID_STATUSES:
            errors.append(
                f"{rel}: Invalid status '{status}' (expected one of {sorted(VALID_STATUSES)})."
            )

        # Check index.md registration in same directory
        idx_text = index_contents.get(path.parent)
        if idx_text is not None:
            rel_from_okf = "/" + path.relative_to(okf_dir).as_posix()
            candidates = (f"({path.name})", f"(./{path.name})", f"({rel_from_okf})")
            if not any(c in idx_text for c in candidates):
                warnings.append(
                    f"{rel}: Concept is not listed in {path.parent.relative_to(root)}/index.md."
                )

        # Check bundle-relative links inside body
        clean_body = strip_fenced_code_blocks(body)
        for match in LINK_RE.finditer(clean_body):
            target = match.group(1).strip().split("#", 1)[0]
            if target.startswith("/") and not target.startswith("//"):
                target_path = okf_dir / target.lstrip("/")
                if not target_path.exists():
                    warnings.append(f"{rel}: Unresolved OKF link '{target}'.")

    return concept_count


def load_ng_expressions(root: Path) -> list[str]:
    style_path = root / "okf" / "style" / "style-guide.md"
    if not style_path.is_file():
        return []

    text = style_path.read_text(encoding="utf-8")
    in_section = False
    ng_words: list[str] = []

    for line in text.splitlines():
        if re.match(r"^#{1,6}\s+NG表現リスト\s*$", line.strip()):
            in_section = True
            continue
        if in_section and re.match(r"^#{1,6}\s+", line.strip()):
            break
        if in_section:
            m = NG_ITEM_RE.match(line)
            if m:
                word = m.group(1).strip()
                if word:
                    ng_words.append(word)

    return ng_words


def check_episodes(root: Path, ng_words: list[str], warnings: list[str]) -> list[tuple[str, int]]:
    ep_dir = root / "novel" / "episodes"
    if not ep_dir.is_dir():
        return []

    stats: list[tuple[str, int]] = []
    for path in sorted(ep_dir.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        has_fm, _, body, _ = split_frontmatter(text)
        content = body if has_fm else text
        char_count = len(re.sub(r"\s+", "", content))
        stats.append((rel, char_count))

        if ng_words:
            for line_no, line in enumerate(text.splitlines(), start=1):
                for word in ng_words:
                    if word in line:
                        warnings.append(f"{rel}:{line_no}: NG表現 '{word}' が含まれています。")

    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify OKF v0.2 bundle and novel manuscripts.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Project root directory (default: parent of scripts/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with non-zero status on warnings as well as errors.",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    errors: list[str] = []
    warnings: list[str] = []

    check_zone_identifiers(root, errors)
    concept_count = check_okf_bundle(root, errors, warnings)
    ng_words = load_ng_expressions(root)
    ep_stats = check_episodes(root, ng_words, warnings)

    print(f"=== Novel / OKF Check ({root}) ===")
    print(f"OKF concepts checked : {concept_count}")
    print(f"Style NG expressions : {len(ng_words)}")
    print(f"Episodes checked     : {len(ep_stats)}")
    if ep_stats:
        total_chars = sum(c for _, c in ep_stats)
        for rel, count in ep_stats:
            print(f"  - {rel}: {count:,} chars (non-whitespace)")
        print(f"  Total: {total_chars:,} chars")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  [ERROR] {e}")

    if not errors and not warnings:
        print("\nResult: PASS (0 errors, 0 warnings)")
    elif not errors:
        print(f"\nResult: PASS with {len(warnings)} warning(s)")
    else:
        print(f"\nResult: FAIL ({len(errors)} error(s), {len(warnings)} warning(s))")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
