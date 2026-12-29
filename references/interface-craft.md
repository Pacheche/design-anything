# Interface craft (surfaces, type, color, layout, a11y, copy)

Apply these design-engineering standards while building and polishing any web or app interface. A broken interaction always outranks visual polish.

## 1. Surfaces, radii and icons

- **Concentric border radius:** inner radius = outer radius − padding (`r_inner = max(0, r_outer - pad)`). Mismatched nested corners read immediately as amateur.
- **Crisp borders and layered shadows:** combine a subtle hairline outline (`oklch(0 0 0 / 0.08)` in light mode, `oklch(1 1 1 / 0.10)` in dark mode) with 2–3 soft shadow layers at decreasing opacity instead of one heavy blurry drop shadow. Avoid card-inside-card nesting when whitespace or a hairline divider works better.
- **Optical alignment:** icons next to text, play triangles inside circles and rounded buttons often need a 1–2 px optical nudge rather than blind geometric centering. The nested-radius formula assumes an even gap; when padding differs per side, judge the corner by eye. Keep one consistent icon library and stroke weight across the surface.

## 2. Typography

- **Clear hierarchy:** pair at most two typefaces (or one versatile family with disciplined weight/size contrast). Keep body copy readable (`15–17px` web, line-height `1.45–1.6`, measure `60–75ch`).
- **Display details:** tighten letter-spacing on large headlines (`-0.02em` to `-0.04em`), line-height `1.05–1.15`, `text-wrap: balance` on headings and `text-wrap: pretty` on paragraphs.
- **Numbers & truncation:** use `font-variant-numeric: tabular-nums` on tables, counters, prices and timers so columns align and live updates do not jitter. Always pair `text-overflow: ellipsis` with `min-width: 0` inside flex/grid parents and provide a way to read truncated critical labels.
- **Punctuation & casing:** avoid tracked ALL-CAPS eyebrows above every heading; prefer sentence case a step smaller. Never italicize a single word inside a roman display heading as an automatic trope.

## 3. Color systems

- **Perceptual ramps:** define ramps in `oklch()` so lightness steps feel even across hues. Give dark mode its own values instead of inverting the light ones (see Dark mode below).
- **Semantic discipline:** reserve the primary accent for primary actions, active selection and focal moments. Status colors must tell the truth (red = error/destructive, amber = warning, green = positive).
- **Contrast:** verify WCAG 2.2 AA (`4.5:1` normal text, `3:1` large text and UI controls/borders) in both light and dark themes and in every state: a hover fill that turns lighter can lose its white label. Set `color-scheme: light dark` on `<html>` so scrollbars and native controls match.

### Dark mode

Percentages and hex values here are starting points: tune them to the brand, font and screen.

- **Canvas:** default to a near-black grey (around `#0E0F12`) rather than `#000`; it softens the glare of light text and leaves room for darker and lighter layers. Pure black is still a valid deliberate choice, such as an OLED theme, a media viewer or a brand that owns it.
- **Elevation:** dark shadows barely register on a dark canvas, so make each raised layer a step lighter (e.g. `#1A1C21` on `#0E0F12`) and add a 1 px light hairline at roughly 8–10%. That hairline only decorates: an input or control whose edge is needed to identify it still requires `3:1`.
- **Text:** soften pure white and keep the hierarchy: about 87% white for titles and body, about 60% for secondary text. Prefer opaque tokens when text crosses images or several surfaces, since alpha text changes with whatever is behind it.
- **Accents:** lower the chroma of neon light-mode accents, then choose the label color by measurement. White on a bright green can fall near `1.4:1`; a calmer green with a dark label can pass comfortably.
- **Weight:** light text on dark tends to look heavier. Compare both themes side by side and, if titles look bolder, drop one step (600 → 500) when the font has that weight. Do not thin small or already light text.
- **Measure the composite:** compute contrast from the final color after opacity is blended over the actual surface, on every elevation level and in hover, disabled and selected states.

## 4. Layout and adaptivity

- **Resilient containers:** use `overflow-x: clip` on `html, body` (never `hidden`, which breaks `position: sticky`, and never `100vw` widths). Use `minmax(0, 1fr)` on grid tracks holding images or long strings.
- **Grouping by proximity:** keep tighter spacing inside a group than between groups; align edges on a clear grid rather than centering every block.
- **Hint at overflow:** when a row scrolls sideways, let the last visible item be cut by the edge or fade that edge with a mask, and drop the fade at the end of the scroll. A row that happens to end on a full item looks complete.
- **Wide tables on a phone:** keep the identifying column `sticky` with an opaque background, but only while it leaves room for at least one full data column at 320 px; past that, recompose the rows as cards.
- **Comparisons:** offer "Show only differences" and mark the cells that differ with more than color. Keep the full table one tap away and say how many equal rows are hidden.
- **Translation & zoom resilience:** allow buttons and nav items to breathe for ~30% longer labels (e.g. Spanish/German) and verify layout integrity at 200% browser zoom.

## 5. Accessibility (WCAG 2.2)

- **Native elements first:** `<button>` for actions, `<a href>` for navigation, `<label>` bound to every input.
- **Keyboard & focus:** every interactive control is reachable via `Tab`, operates via `Enter`/`Space`/arrows where standard, restores focus when dialogs/popovers close, and shows an instant, high-contrast `:focus-visible` ring.
- **Fields before the error:** show password rules from the start, allow paste and password managers, and offer a reveal button that names its state. Mark whichever is the minority, optional or required, in words. Put the expected format in persistent help text ("DD/MM/YYYY"), since a placeholder disappears on typing, and accept reasonable variants.
- **Touch & forms:** minimum `44×44 px` tap targets on mobile; inline, specific error messages tied via `aria-describedby`; `aria-live="polite"` for async status updates.
- **Buttons:** when no system sets the padding, start near 1:2 (12 px vertical, 24 px horizontal) and adjust to the label and density; icon-only buttons stay square. Touch has no hover, so the resting state must already read as a button and `:active` must answer the press.

## 6. Product micro-copy

- Write labels, empty states, errors and confirmations in the product's voice: state what happened and what the user can do next.
- Action buttons name the action or its result ("Delete project", "Download size guide"), not vague "OK" / "Submit". A short generic label is fine when the heading beside it already names the task.
- Empty states explain why the list is empty and offer the single next action.

Synthesized from Jakub Krehel's `better-*` interface skills, Impeccable and Hallmark.
