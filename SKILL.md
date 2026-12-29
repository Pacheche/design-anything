---
name: design-anything
description: "Design and build high-craft interfaces from scratch or through full redesigns: websites, landing pages, web and mobile apps, design systems (DESIGN.md), components, micro-interactions, scroll-driven 3D sites, HTML presentations and editorial or architecture diagrams. Gives coding agents art direction, design-engineering craft, prototyping workbenches and browser verification. For removing AI slop from existing work, pair with unslop-anything."
metadata:
  version: "0.11.0"
  author: Pacheche
  source: https://github.com/Pacheche/design-anything
---

# Design Anything

Good design is a chain of deliberate decisions tied to one product, one audience and one job. Coding agents default to generic layouts because they skip art direction and jump straight to markup. This skill gives the agent a designer's workflow and a design engineer's craft: establish the brief, commit to a direction, build with exact visual and interaction tokens, prototype states and variants when needed, and verify the rendered result in a real browser.

This skill **designs and builds**. To audit or strip AI slop from existing UI, copy or code, use `unslop-anything` (ideally as a final QA pass after building).

## What this skill can do (at a glance)

If a user asks what this skill does or how to use it, summarize these capabilities simply:
- **Art direction & design systems:** turn a brief into 3 genuinely different visual directions, a 3-layer token system and a `DESIGN.md` grounded in the product's real industry.
- **Websites, landings & editorial redesigns:** job-first layouts, conversion blueprints, photography-led editorial pages and safe pre-redesign inventories.
- **Interface & mobile craft:** concentric radii, layered shadows, optical alignment, typography/OpenType, OKLCH color ramps, dark mode, WCAG 2.2 accessibility, product micro-copy, native iOS/Android ergonomics, exact component names and 16 named screen-transition patterns.
- **Motion & product illustrations:** role-based curves/springs, mascot/carrier choreography, animated showcases and faux product UI hero shots.
- **Prototyping workbenches:** 3-variant inline pickers, state-machine workbenches (empty, loading, error, etc.) and hostile-scenario break harnesses.
- **Product readiness:** launch checks for apps with accounts, payments, uploads or AI: ownership and input tests, perceived speed, spending limits, consent and error visibility.
- **Special formats & verification:** scroll-driven 3D sites (with fallbacks), self-contained HTML slide decks, clean inline-SVG editorial/architecture diagrams, optional Figma/Stitch/Uizze/OpenDesign workflows, plus the static Floor checker (`scripts/design_check.py`) and desktop/mobile browser checks.
- **Open prompts:** when the user gives a vague request ("design something for X"), propose 3 concrete direction/format options with a recommendation before writing code.

## Route the request

Paths are relative to this skill's folder. Load only the references the task needs.

| You are designing | Read |
|---|---|
| Direction, brand tokens, `DESIGN.md`, visual exploration or a new design system | `references/direction-and-systems.md` |
| A website, landing page, marketing site or editorial redesign | `references/web-and-landings.md`, `references/direction-and-systems.md` |
| UI surfaces, typography, color, layout, accessibility or product micro-copy | `references/interface-craft.md` |
| Naming overlays, controls or screen transitions precisely (16 transition patterns) | `references/component-vocabulary.md` |
| Faux product UI: hero or feature-card shots, bento grids, animated product demos | `references/product-illustrations.md`, `references/direction-and-systems.md` |
| Animations, transitions, micro-interactions or animated product showcases | `references/motion-and-interaction.md` |
| Exploring component variants, designing all states or stress-testing edge cases | `references/prototyping-and-states.md` |
| Designing from a reference site, screenshot, Figma file or Google Stitch MCP | `references/references-and-tools.md` |
| Mobile app screen (iOS, Android, React Native, Expo, Flutter, SwiftUI) | `references/mobile.md`, `references/interface-craft.md` |
| Scroll-driven 3D experience, HTML presentation deck or editorial/architecture diagram | `references/special-formats.md` |
| Accounts, saved data, payments, uploads or AI features; launch readiness, perceived speed, spending limits, consent | `references/product-readiness.md` |
| Pre-ship browser check and non-negotiable floor | `references/verification.md` |

## Pick the surface mode first

Every surface has a job that sets how much expression belongs on screen:

- **Persuade** (landing, marketing, pricing): the visitor decides. Commit to a distinct direction, real imagery, a clear hierarchy and one primary action.
- **Operate** (app, dashboard, editor, settings): the visitor finishes a task. Scanability, spatial clarity, fast feedback and platform conventions beat ornament; brand lives in precise details.
- **Read** (docs, articles, changelog, help): the visitor understands. Measure (60–75 ch), typographic rhythm and navigation lead.
- **Experience** (portfolio, gallery, interactive showcase, 3D scroll): the work leads from the first screen; chrome recedes.

For sign-in, paired actions, multi-step flows, lists with a detail view, uploads, purchasing, comparisons, undoable actions, menus or data entry, use [task rehearsals](references/task-rehearsals.md) to test the primary action, partial failure and recovery before styling. When a finished screen still feels cheap, check how its states connect in `references/motion-and-interaction.md` (section 3).

## Workflow

1. **Guided intake (read first, never guess on a thin prompt).** Inspect existing brand files, `DESIGN.md`, theme tokens, component libraries and real assets first. Whenever key information is missing (goal, audience, real assets/proof, tone, platform or constraints), stop and ask **at most 4 plain-language questions** with **numbered choices and one (Recommended) option** so even users who do not know design terminology can steer the result cleanly. Skip waiting only when all details are present or the user explicitly said "just decide and build it". When the request is only "make it nicer", list named changes someone can check ("days left leads the screen; type goes from 12 sizes to 4"), keep the data identical and apply them one at a time.
2. **Define the direction (`references/direction-and-systems.md`).** Name the product's job in one sentence, define the surface mode, and for new looks propose **three genuinely different directions** (different material, type character and hero structure, not three tints of the same layout). Wait for the user's pick unless they said "just do it".
3. **Establish or reuse tokens.** Work through the project's existing design system when one exists. For greenfield work, write a compact token layer (`:root` CSS variables or `DESIGN.md`: primitive → semantic → component) before writing screens.
4. **Build hero or core flow first.** Design around real content, real product screenshots and real data. Never invent testimonials, metrics, logos or claims.
5. **Apply craft passes (`references/interface-craft.md`, `references/motion-and-interaction.md`).** Tighten optical alignment, concentric radii, typographic scale and wrapping, OKLCH color contrast, keyboard/ARIA accessibility, and purposeful motion with `prefers-reduced-motion`.
6. **Prototype when uncertain (`references/prototyping-and-states.md`).** Use a variant picker when layout/density is open, a state-machine workbench for stateful components, and a hostile-scenario break page to stress-test long copy, empty states and narrow viewports.
7. **Verify the floor and the render (`references/verification.md`).** Run the static floor checker:
   ```bash
   python3 <skill folder>/scripts/design_check.py <files or folders>
   ```
   (On Windows, use `py`.) Then open the rendered output at desktop (`1280x800`) and mobile (`390x844`), inspect contrast, focus, wrapping and overflow, and fix every Floor failure before handing back. Optionally run `unslop-anything` in detect mode as a final anti-slop check.

## The Floor (non-negotiable)

Never ship a build that violates any of these:

1. **Tokenized styling:** colors and font families come from `:root` or the project's theme tokens, not scattered literals.
2. **Real content only:** never invent metrics, testimonials, customer logos, case studies or fake form-success states.
3. **Safe layout:** `overflow-x: clip` (never `overflow-x: hidden` on root or `100vw` widths that cause horizontal scroll); `minmax(0, 1fr)` on image-bearing grid tracks; `min-width: 0` on flex/grid text containers.
4. **Accessible interaction:** visible `:focus-visible` on every interactive control, WCAG AA contrast (4.5:1 body, 3:1 large text/UI), and semantic HTML/ARIA.
5. **Motion discipline:** never `transition: all`; never animate layout properties (`width`, `height`, `top`, `left`); always honor `prefers-reduced-motion: reduce`; keep content readable before JS loads.
6. **First-screen integrity:** on a landing page, the headline, one clear value sentence and the primary action fit cleanly in `1280x800` without crowding; on mobile (`390px`), zero horizontal overflow and tap targets ≥ 44×44 px.
7. **Brand wins over skill defaults:** a user-pinned palette, font, library or brand manual overrides any starting point in these references.

## Template test

Swap the product name for a competitor's. If the layout, visual moment and copy still fit without edits, the direction is too generic: sharpen the composition, imagery and signature detail before calling it done.
