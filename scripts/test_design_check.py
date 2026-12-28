#!/usr/bin/env python3
"""Unit tests for design_check.py."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import design_check  # noqa: E402


class DesignCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, name: str, content: str) -> Path:
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return p

    def test_clean_css_and_html_pass(self) -> None:
        self.write(
            "styles.css",
            """
:root { --bg: #faf9f6; --ink: #141414; }
html, body { overflow-x: clip; background: var(--bg); color: var(--ink); }
.btn { transition: transform 160ms cubic-bezier(0.23, 1, 0.32, 1), opacity 160ms ease-out; }
.btn:focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) {
  .btn { transition: none; }
}
""",
        )
        self.write(
            "index.html",
            """<!doctype html>
<html lang="en">
<head><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body><main class="container"><h1>Clear heading</h1></main></body>
</html>
""",
        )
        buf = StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            rc = design_check.main([str(self.root)])
        finally:
            sys.stdout = old
        self.assertEqual(rc, 0)
        self.assertIn("0 Floor finding(s) in 2 file(s).", buf.getvalue())

    def test_catches_all_floor_violations(self) -> None:
        self.write(
            "bad.css",
            """
html, body { overflow-x: hidden; width: 100vw; }
.card { transition: all 0.3s ease; }
.drawer { transition: height 0.2s ease; transform: scale(0); }
button { outline: none; }
""",
        )
        self.write(
            "bad.html",
            """<meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=no">""",
        )
        buf = StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            rc = design_check.main(["--json", str(self.root)])
        finally:
            sys.stdout = old
        self.assertEqual(rc, 1)
        data = json.loads(buf.getvalue())
        rules = {f["rule"] for f in data["findings"]}
        self.assertEqual(
            rules,
            {
                "root-overflow-x-hidden",
                "no-100vw",
                "no-transition-all",
                "no-layout-transition",
                "no-scale-zero",
                "outline-without-focus-visible",
                "missing-reduced-motion",
                "no-zoom-disable",
            },
        )

    def test_outline_none_allowed_when_focus_visible_present(self) -> None:
        p = self.write(
            "ok.css",
            """
button:focus { outline: none; }
button:focus-visible { outline: 2px solid currentColor; }
""",
        )
        findings = design_check.scan_file(p)
        self.assertEqual(findings, [])

    def test_tailwind_classes_flagged(self) -> None:
        p = self.write("Card.tsx", '<div className="w-screen transition-all">Hi</div>')
        rules = {f.rule for f in design_check.scan_file(p)}
        self.assertEqual(rules, {"no-100vw", "no-transition-all"})

    def test_paste_block_only_when_handler_just_cancels(self) -> None:
        blocked = (
            '<input onpaste="return false">',
            '<input onpaste="event.preventDefault()">',
            '<input onPaste={(e) => e.preventDefault()} />',
            '<input onPaste={e => {\n  e.preventDefault();\n}} />',
            '<input onPaste={() => false} />',
            '<input onPaste={() => { return false; }} />',
            '<input onPaste={function () { return false; }} />',
            '<input onPaste={(e: React.ClipboardEvent) => { e.stopPropagation(); e.preventDefault(); }} />',
            '<input onPaste={(e) => { e.preventDefault(); e.stopPropagation(); }} />',
            '<input @paste.prevent />',
            '<input v-on:paste.stop.prevent>',
            '<input on:paste|preventDefault />',
        )
        allowed = (
            '<input onPaste={handlePaste} />',
            '<input onPaste={(e) => { e.preventDefault(); insert(clean(e)); }} />',
            '<input onpaste="track()">',
            '<input onpaste="return false || handle(event)">',
            '<input onpaste="return false, track()">',
            '<input onPaste={(e) => e.stopPropagation()} />',
            '<input onPaste={() => track()} />',
            '<input @paste.prevent="insertClean" />',
            '<input on:paste|preventDefault={insertClean} />',
            '<input onpaste="' + " " * 5000 + 'x">',
        )
        for i, src in enumerate(blocked + allowed):
            rules = {f.rule for f in design_check.scan_file(self.write(f"p{i}.tsx", src))}
            self.assertEqual("no-paste-block" in rules, src in blocked, src)

    def test_empty_folder_returns_2(self) -> None:
        buf = StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            rc = design_check.main([str(self.root)])
        finally:
            sys.stdout = old
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
