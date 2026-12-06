# Special visual formats (3D scroll, presentations, diagrams)

Load only when the user specifically asks for one of these formats. Keep them self-contained, intentional and readable — never force a 3D world or heavy animation onto an ordinary marketing page or app.

## 1. Scroll-driven 3D web experiences (Scroll World pattern)

Use only for **Experience**-mode showcases or brand storytelling where continuous spatial flight serves the narrative:
- **Continuous camera path:** scrub one connected camera flight through distinct scenes via scroll progress (`0 → 1`) with smooth easing rather than jarring hard cuts.
- **Performance budget:** cap DPR (`Math.min(window.devicePixelRatio, 2)`), instance repeated geometry, lazy-load heavy textures, pause rendering when off-screen or tab-hidden, and verify smooth frame pacing on mid-range hardware.
- **Hard fallbacks:** provide a clean static/2D narrative fallback when WebGL is unavailable, on low-power mobile devices, or when `prefers-reduced-motion: reduce` is enabled. Keep text overlays legible with high contrast and accessible DOM markup for screen readers and SEO.

## 2. HTML presentations and decks (Frontend Slides pattern)

Use when building a self-contained HTML slide deck (`16:9` default):
- **One idea per slide:** generous margins, clear visual hierarchy, high contrast readable from across a room; never cram paragraphs or bullet walls onto slides.
- **Zero-dependency portability:** bundle into a single HTML file (or clean local assets) with full keyboard navigation (`ArrowLeft`, `ArrowRight`, `Space`, `Home`, `End`, `F` for fullscreen), slide counter/progress indicator, and responsive viewport scaling so slides never clip on 1280×720 or 1920×1080.
- **Print / PDF ready:** include `@media print` rules so each slide exports cleanly to one landscape page.

## 3. Editorial and architecture diagrams (Diagram Design / Archify pattern)

Use when visualizing systems, workflows, sequences, data lineage, state machines or conceptual frameworks instead of generic Mermaid defaults:
- **Truth first:** when diagramming real software, inspect the actual codebase/config before drawing any node or edge — never invent components or flows.
- **Clean inline SVG + HTML:** crisp geometry, flat or hairline surfaces (no muddy drop shadows), generous node padding, consistent arrow routing with zero overlapping labels, clear legend and directional flow (`LR` or `TD`).
- **Explorable & exportable:** support light and dark themes via CSS variables, optional subtle trace/highlight on hover or click (respecting `prefers-reduced-motion`), and clean standalone SVG/PNG export.

Synthesized from Scroll World, Frontend Slides, Diagram Design and Archify.
