# Motion and interaction

Every animation must answer one question: what does it help the user understand, orient to, or feel? If removing the motion makes the interaction faster and clearer, remove it.

## 1. Curves and durations by role

| Role | Duration | Curve / Spring |
|---|---|---|
| Micro-feedback (press, toggle, check) | 100–160 ms | `ease-out` or snappy spring (`stiffness: 400, damping: 30`) |
| UI transitions (menus, tooltips, tabs) | 150–250 ms | Strong ease-out `cubic-bezier(0.23, 1, 0.32, 1)` |
| Drawers, modals, shared-element moves | 250–400 ms | `cubic-bezier(0.22, 1, 0.36, 1)` or spring (`damping` 0.8–1.0) |
| Exits | 30–50% faster than enter | Simpler, simultaneous; never reverse-stagger an exit |

- **Never `ease-in` on an entrance:** it feels sluggish right when the user is waiting.
- **Never enter from `scale(0)`:** start popovers, modals and menus around `scale(0.95–0.98)` with `opacity: 0` and an origin anchored to the trigger (`transform-origin`).

## 2. Concrete recipes

- **Enter / Exit:** pair small displacement (`4–12 px`) with opacity and subtle scale; ensure exiting elements do not trap pointer events (`pointer-events: none`) or block focus.
- **Icon swaps (e.g. copy → check):** cross-fade with tiny scale (`0.85 → 1`) and 1–2 px blur over ~150 ms in a fixed-size container so layout never shifts.
- **Shared layout (tabs, segmented controls):** move one active indicator between items (`layoutId` or measured `transform`) instead of fading separate backgrounds.
- **Stagger:** sibling rows or cards that arrive on their own enter 30–50 ms apart, first six only; the rest arrive with the sixth. Content inside a moving container arrives with it.
- **Paths and weight:** bow long diagonal trips slightly instead of drawing a straight line. Keep squash, anticipation and follow-through for rare or playful moments; a delete dialog gets none of them.
- **Interruptibility:** mid-flight reversals (rapid hover, repeated keyboard presses, closing while opening) must redirect smoothly from the current visual state; springs handle this naturally.
- **Drag & gestures:** follow the pointer 1:1 with resistance past bounds, project velocity to pick the snap target on release, and always provide a click/keyboard alternative.
- **Optional reference:** [Dinggao UI](https://github.com/VaneAi888/dinggao-ui/tree/2e40511bdd1ecd35f1777efdffe5926946b95c52/components) has 12 standalone HTML demos under MIT. Compare how a control follows the pointer and settles on release. Test keyboard access and reduced motion on your own version.
- **Screen transitions:** name the exact transition pattern (`push`, `modal`, `crossfade`, `shared element`, `collapsing header`, etc.) from `references/component-vocabulary.md` instead of asking for a generic transition.
- **Character / icon carrier choreography (product showcases & hero moments):** use one minimal vector mascot or brand mark as a spatial bridge across scenes. Animate it with expressive squash-and-stretch hops, open headline text horizontally so the icon lands inline inside the sentence (*"Give your [icon] a phone"*), have it interact with simplified UI micro-scenes (rising phone frame, spring message bubbles, layered cards), and carry the same mark across a light-to-dark world shift into the brand lockup.

## 3. Continuity between two states

An interface can look finished and still feel cheap because states swap in one frame. Keep layout, color and copy fixed, change only the transition, and compare both versions side by side. Use a row only when the product has that interaction.

| Moment | Connect the states | Check |
|---|---|---|
| Theme switch | One reveal growing from the toggle, or an instant swap. Never let each element fade on its own clock | Keyboard toggle has a sensible origin; reduced motion swaps at once |
| Stepper | Fill the line to the next node, then activate that node (about 220 ms) | Going back and failed validation also read correctly |
| Skeleton to content | Fade inside identical bounds | No layout shift, no skeleton flash on fast responses |
| Password rules | Mark each rule as it is met while typing, and unmark it on delete | Rules visible before the first error; not conveyed by color alone |
| Swipe action | Reveal the action with the finger, then snap | The same action exists as a button or menu |
| Hold to confirm | Fill for about 1.2 s and cancel on early release | Provide a keyboard and switch-control route; prefer Undo when the action is reversible |
| Text toolbar | Anchor to the selection bounds and follow them | Stays in the viewport and does not cover the selected text |
| Dragging several files | Gather them into one stack with a count | The count is announced and the drop target is named |
| Last item removed | Mark it, collapse the row (about 200 ms), then bring in the empty state (about 220 ms) | Focus moves somewhere useful; Undo restores the row |
| Rare completion | A small burst that fades within about 400 ms | Decorative only; skip it for repeated tasks |

Dock-style magnification suits a small pointer-driven launcher, not primary navigation. Blurring the surroundings to isolate one figure suits a demo or a guided step; in a working dashboard it hides data people need. The timings are starting values taken from on-screen labels in demos, so tune them in the product.

## 4. Performance and accessibility rules

- **GPU-only properties:** animate `transform`, `opacity` and `clip-path`. Never `transition: all` and never animate `width`, `height`, `top`, `left` or `margin`.
- **Frequency check:** high-frequency actions (keyboard shortcuts, typing, table row selection, command palettes) should be instant or ultra-short; decorative animation on repeated actions creates friction.
- **`prefers-reduced-motion: reduce`:** replace spatial travel and parallax with instant state changes or short opacity cross-fades; never hide content behind scroll-triggered animations that fail without motion or JS.

## 5. Animated product showcases (`design-to-motion`)

When turning a static Figma frame or product screenshot into an animated website visual or MP4/GIF showcase:
- Keep real page headings and body copy as selectable, accessible HTML (for SEO and screen readers); animate only the visual showcase layer.
- Make each UI element act out what it represents (a chart drawing, a list item arriving, a prompt typing) on a deterministic clock rather than floating cards up and down.

Synthesized from Emil Kowalski's motion skills, Jakub Krehel's `better-motion` and Elaya's `design-to-motion`.
