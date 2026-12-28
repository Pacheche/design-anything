#!/usr/bin/env python3
"""Static Floor checker for design-anything (Python 3 stdlib only).

Checks HTML, CSS, SCSS, JSX, TSX, Vue and Svelte files against mechanical
non-negotiable Floor rules. Exit 0 = no findings, 1 = findings, 2 = nothing scanned.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

SUPPORTED_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
CSS_EXTS = {".css", ".scss"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", ".astro", "__pycache__", ".venv", "venv"}


@dataclass
class Finding:
    file: str
    line: int
    rule: str
    message: str
    snippet: str


RE_TRANSITION_ALL = re.compile(r"\btransition\s*:\s*all\b|transition-all\b", re.IGNORECASE)
RE_LAYOUT_TRANSITION = re.compile(
    r"\btransition(?:-property)?\s*:[^;\n]*\b(width|height|top|left|right|bottom|margin)\b",
    re.IGNORECASE,
)
RE_100VW = re.compile(r"(?:width|min-width|max-width)\s*:\s*100vw\b|\bw-screen\b", re.IGNORECASE)
RE_OVERFLOW_X_HIDDEN_ROOT = re.compile(
    r"(?:^|[,}\s])(?:html|body)\s*(?:,\s*(?:html|body)\s*)*\{[^}]*overflow-x\s*:\s*hidden\b",
    re.IGNORECASE | re.DOTALL,
)
RE_ZOOM_DISABLE = re.compile(
    r"<meta[^>]+viewport[^>]+(?:user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b)",
    re.IGNORECASE,
)
RE_INLINE_SCALE_ZERO = re.compile(r"scale\(\s*0(?:\.0+)?\s*\)", re.IGNORECASE)
# Only handlers that do nothing but cancel; editors that cancel and insert their own text are fine.
RE_PASTE_BLOCK = re.compile(
    r"\bonpaste\s*=\s*[\"'{]\s*"
    r"(?:(?:\(\s*(?:\w+(?:\s*:\s*[\w.<>]+)?\s*)?\)|\w+)\s*=>\s*(?:false\s*\}|(?=\S))|function(?:\s+\w+)?\s*\(\s*(?:\w+\s*)?\)\s*)?"
    r"(?:(?<=\})|(?:\{\s*)?(?:\w+\.stopPropagation\(\)\s*;\s*)*(?:return\s+false|(?:return\s+)?\w+\.preventDefault\(\))\s*"
    r"(?:;\s*(?:return\s+false|\w+\.stopPropagation\(\))\s*)*(?:;\s*)?(?:\}\s*)?[\"'}])"
    r"|(?:@|v-on:)paste(?=[.\w]*\.prevent\b)[.\w]+(?![\w.]|\s*=)"
    r"|\bon:paste\|(?=[\w|]*preventDefault\b)[\w|]+(?![\w|]|\s*=)",
    re.IGNORECASE,
)
RE_HAS_MOTION = re.compile(r"@keyframes\b|\banimation\s*:|\btransition\s*:", re.IGNORECASE)
RE_HAS_REDUCED_MOTION = re.compile(r"prefers-reduced-motion", re.IGNORECASE)
RE_OUTLINE_NONE = re.compile(r"outline\s*:\s*(?:none|0)\b", re.IGNORECASE)
RE_FOCUS_VISIBLE = re.compile(r":focus-visible\b|focus-visible:", re.IGNORECASE)


def iter_files(paths: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_file():
            if p.suffix.lower() in SUPPORTED_EXTS:
                found.append(p)
        elif p.is_dir():
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for fname in sorted(files):
                    fp = Path(root) / fname
                    if fp.suffix.lower() in SUPPORTED_EXTS:
                        found.append(fp)
    return found


def line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def scan_file(path: Path) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []

    findings: list[Finding] = []
    lines = text.splitlines()
    file_str = str(path)

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//") or stripped.startswith("/*") or stripped.startswith("*"):
            continue

        if RE_TRANSITION_ALL.search(line):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "no-transition-all",
                    "Avoid transition: all / transition-all; specify exact GPU properties (transform, opacity).",
                    stripped[:120],
                )
            )
        if RE_LAYOUT_TRANSITION.search(line):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "no-layout-transition",
                    "Avoid transitioning layout properties (width/height/top/left/margin); prefer transform or clip-path.",
                    stripped[:120],
                )
            )
        if RE_100VW.search(line):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "no-100vw",
                    "100vw / w-screen includes scrollbar width and causes horizontal overflow; prefer 100%.",
                    stripped[:120],
                )
            )
        if RE_ZOOM_DISABLE.search(line):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "no-zoom-disable",
                    "Never disable pinch-to-zoom (user-scalable=no or maximum-scale=1).",
                    stripped[:120],
                )
            )
        if RE_INLINE_SCALE_ZERO.search(line):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "no-scale-zero",
                    "Avoid scale(0) pop-ins; enter from ~0.95-0.98 with opacity.",
                    stripped[:120],
                )
            )
        if RE_OUTLINE_NONE.search(line) and not RE_FOCUS_VISIBLE.search(text):
            findings.append(
                Finding(
                    file_str,
                    idx,
                    "outline-without-focus-visible",
                    "outline: none/0 found without a :focus-visible replacement in this file.",
                    stripped[:120],
                )
            )

    for m in RE_PASTE_BLOCK.finditer(text):
        ln = line_number_at(text, m.start())
        if lines[ln - 1].strip().startswith(("//", "/*", "*", "<!--", "{/*")):
            continue
        findings.append(
            Finding(
                file_str,
                ln,
                "no-paste-block",
                "Never block paste; it breaks password managers and long codes.",
                lines[ln - 1].strip()[:120] if ln <= len(lines) else "",
            )
        )

    for m in RE_OVERFLOW_X_HIDDEN_ROOT.finditer(text):
        ln = line_number_at(text, m.start())
        findings.append(
            Finding(
                file_str,
                ln,
                "root-overflow-x-hidden",
                "Use overflow-x: clip on html/body instead of overflow-x: hidden (hidden breaks position: sticky).",
                lines[ln - 1].strip()[:120] if ln <= len(lines) else "",
            )
        )

    if path.suffix.lower() in CSS_EXTS and RE_HAS_MOTION.search(text) and not RE_HAS_REDUCED_MOTION.search(text):
        findings.append(
            Finding(
                file_str,
                1,
                "missing-reduced-motion",
                "Stylesheet defines animations/transitions without a @media (prefers-reduced-motion: reduce) rule.",
                file_str,
            )
        )

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check UI files against design-anything Floor rules.")
    parser.add_argument("paths", nargs="+", help="Files or folders to check")
    parser.add_argument("--json", action="store_true", help="Output findings as JSON")
    args = parser.parse_args(argv)

    files = iter_files(args.paths)
    if not files:
        print("NOT CHECKED: no supported UI files found in the given paths.")
        return 2

    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(scan_file(f))

    if args.json:
        print(json.dumps({"files": len(files), "findings": [asdict(x) for x in all_findings]}, indent=2))
    else:
        for item in all_findings:
            print(f"{item.file}:{item.line} [{item.rule}] {item.message}")
            if item.snippet and item.snippet != item.file:
                print(f"    {item.snippet}")
        print(f"\n{len(all_findings)} Floor finding(s) in {len(files)} file(s).")
        print("Zero hits never replaces inspecting the rendered desktop (1280x800) and mobile (390x844) views.")

    return 1 if all_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
