<p align="center">
  <img src="assets/banner.svg" alt="Design Anything: art direction, design systems, interface craft, motion and prototyping for coding agents" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-161616?style=flat-square"></a>
  <a href="https://github.com/Pacheche/design-anything/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/Pacheche/design-anything?style=flat-square&color=E85D3F&label=release"></a>
  <img alt="Claude Code, Codex, Gemini CLI, OpenCode" src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Gemini%20CLI%20%C2%B7%20OpenCode-2C46F0?style=flat-square">
</p>

One agent skill for designing and building high-craft interfaces from scratch or through full redesigns: websites, landing pages, web and mobile apps, design systems (`DESIGN.md`), components, micro-interactions, scroll-driven 3D sites, HTML presentations and editorial or architecture diagrams.

Built as the constructive counterpart to [`unslop-anything`](https://github.com/Pacheche/unslop-anything): **`design-anything`** designs and builds with craft; **`unslop-anything`** audits and strips AI slop from existing work.

```mermaid
flowchart LR
  B([Brief & real assets]) --> D[Direction & 3 candidates]
  D --> T[Tokens / DESIGN.md]
  T --> C[Build + Interface Craft + Motion]
  C --> P[Variants, States & Break Harness]
  P --> V[Floor check + Browser verify]
  V -. optional final QA .-> U[unslop-anything]
```

## Install

```bash
npx skills add Pacheche/design-anything -g -y
```

Or clone directly into your agent's skills directory (`~/.claude/skills/design-anything`, `~/.codex/skills/design-anything`, `~/.gemini/antigravity/skills/design-anything`, `~/.config/opencode/skills/design-anything`).

## What is inside

The skill loads references on demand so context stays lean:

| Reference | Covers |
|---|---|
| [`direction-and-systems.md`](references/direction-and-systems.md) | Brief-first workflow, 3 divergent directions, 3-layer token systems (`primitive → semantic → component`) and `DESIGN.md` |
| [`web-and-landings.md`](references/web-and-landings.md) | Job-first websites, conversion landing blueprint, photography-led editorial design and pre-redesign inventory |
| [`interface-craft.md`](references/interface-craft.md) | Concentric radii, layered shadows, optical alignment, typography & OpenType, OKLCH color ramps, dark mode, resilient layouts, WCAG 2.2 accessibility and product micro-copy |
| [`component-vocabulary.md`](references/component-vocabulary.md) | Exact overlay/control names and 16 screen-transition patterns (push, modal, shared element, collapsing header, etc.) |
| [`product-illustrations.md`](references/product-illustrations.md) | Faux product UI stills, hero crops, feature grids, satellites and animated product walkthroughs |
| [`motion-and-interaction.md`](references/motion-and-interaction.md) | Curves and springs by role, enters/exits, icon swaps, shared layout, drag, `prefers-reduced-motion` and animated product showcases |
| [`prototyping-and-states.md`](references/prototyping-and-states.md) | Inline 3-variant picker, state-machine workbench (empty/loading/error/etc.) and hostile-scenario break harness |
| [`references-and-tools.md`](references/references-and-tools.md) | Studying 3–5 references without cloning a brand, authorized screenshot/URL reconstruction, Figma and optional Stitch MCP, Uizze MCP and OpenDesign |
| [`mobile.md`](references/mobile.md) | Native iOS (HIG) and Android (Material 3) ergonomics, safe areas, touch targets and avoiding web-slop on phones |
| [`special-formats.md`](references/special-formats.md) | Scroll-driven 3D experiences (with fallbacks), self-contained HTML slide decks and clean inline-SVG editorial/architecture diagrams |
| [`product-readiness.md`](references/product-readiness.md) | Launch checks for apps with accounts, payments, uploads or AI: ownership and input tests, perceived speed, spending limits, consent and error visibility |
| [`verification.md`](references/verification.md) | Static Floor checker, real-browser desktop (`1280×800`) and mobile (`390×844`) inspection, and handoff to `unslop-anything` |

## Static Floor checker

`scripts/design_check.py` (Python 3, zero dependencies) checks HTML, CSS, SCSS, JSX, TSX, Vue and Svelte files against non-negotiable Floor rules (`transition: all`, layout-property transitions, `100vw` / `w-screen`, `overflow-x: hidden` on `html/body`, `scale(0)` pop-ins, disabled zoom, blocked paste, missing `:focus-visible` and missing `prefers-reduced-motion`):

```bash
python3 scripts/design_check.py src/
python3 scripts/design_check.py --json src/
```

Run tests:

```bash
python3 -I scripts/test_design_check.py
```

## Use

```text
Design a landing page for this product — propose three distinct directions first
Create a DESIGN.md and 3-layer CSS token system for this app
Build three layout variants of this pricing card behind a switcher so I can pick one
Render a state-machine workbench for our billing card (empty, loading, past due, error)
Stress-test this navigation bar with hostile inputs and narrow screens
Build a 10-slide self-contained HTML deck from this outline
Create an interactive inline-SVG architecture diagram of our backend
```

## Pairing with Unslop Anything

- Starting something new, building a design system, redesigning a screen or prototyping states/variants → **`design-anything`**.
- Auditing or stripping generic AI patterns from an existing UI, visual asset, draft or diff → **[`unslop-anything`](https://github.com/Pacheche/unslop-anything)**.

## License

MIT.
