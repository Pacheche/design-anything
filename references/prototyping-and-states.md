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

### Break the flow, not only the component

Run the ones that apply on a test account and check the stored result, not just the screen:

- **Interrupt:** go back mid-payment, go offline mid-upload, close the app mid-onboarding, resume after a timeout on a slow connection.
- **Repeat:** double-tap submit, use the same account on two devices, delete the account and sign up again with the same email.
- **Odd input:** emoji in a name, a 5,000-word bio, an empty email, a password made of one space, a private-relay email shown as a name.
- **Environment:** rotate, largest system text, dark mode, foldable or split screen, a different time zone (streaks and reminders), a right-to-left language with missing translations.
- **Refusal:** deny every permission and still reach the main task.

Fail the run on a duplicated charge or record, lost work, or a raw `undefined`, `null`, `NaN`, translation key or database error on screen.

Synthesized from Jakub Krehel's `variant`, `state-machine` and `break` skills, and Emil Kowalski's `prototype`.
