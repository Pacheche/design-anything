# Prototyping: variants, state machines and stress tests

Use these three focused workbenches when designing or refining a single component or screen before committing to the final implementation. Keep each workbench scoped to **one component** and remove temporary harness files when done.

## 1. Variant picker (explore structure, density or emphasis)

When the best layout for a component is not obvious, build **3 meaningfully different variants** behind an inline switcher on the **real page** (with real surrounding context and tokens) so the user can compare and choose:

- Vary along real design axes: **Structure** (column count, grouping, order), **Density** (compact vs. airy), **Emphasis** (which element leads) or **Interaction model** (inline vs. drawer vs. popover).
- Never produce three near-identical variants that only swap colors or shadows.
- Present them neutrally with a one-line trade-off per variant; remove the picker and unselected variants once the user decides.

## 2. State-machine workbench (design every real state)

Stateful components (billing cards, forms, tables, uploaders, sync banners) fail when only the happy path is designed. Render the component on a throwaway workbench page with mock fixtures and a keyboard-accessible state switcher covering every reachable state:

- `empty` (first-time user vs. zero search results)
- `loading` (skeleton matching final geometry, zero layout shift)
- `populated` (typical data)
- `partial / truncated` (missing optional fields, long names)
- `error` (network failure, validation error with recovery action)
- `disabled / read-only / permission-denied`
- `success / confirmation`

Verify spacing, contrast and copy across every state, then delete the throwaway page in one clean step.

## 3. Break harness (hostile stress test)

Before shipping a critical or reusable component, render it on a single scrollable test page under hostile scenarios and mark every visual break:

- Very long unbroken strings (URLs, emails, 50-character names) and 3-line titles
- Zero items, 1 item, and 50+ items
- Missing images / broken avatars (fallback initials or clean placeholder)
- Narrow mobile width (`320–360 px`) and ultra-wide container (`1440+ px`)
- `200%` text zoom and `~30%` longer translated copy (e.g. Spanish/German)
- Dark mode and `prefers-reduced-motion: reduce`

Fix every observed clipping, overlap, horizontal scroll or lost focus ring, then remove the harness.

Synthesized from Jakub Krehel's `variant`, `state-machine` and `break` skills, and Emil Kowalski's `prototype`.
