# Art direction and design systems

Use this guide before writing screen code on any greenfield design or full redesign.

## 1. Anchor to the job and real material

Write a compact brief before proposing aesthetics:
- **Product sentence:** what this product actually does, for whom, in plain words.
- **Surface mode:** Persuade, Operate, Read or Experience.
- **Primary action:** the single thing the visitor came to do (book, buy, try, read, configure).
- **Real assets:** actual screenshots, product photos, logos, brand colors, licensed photography or data. If an asset is missing, name the gap instead of inventing placeholder proof.
- **Ground in the subject matter:** derive palette, typography, materials and the hero's lead object from the product's actual industry and vernacular. Never reach for a generic SaaS template when the subject has its own visual world (adapted from Anthropic's `frontend-design` principle).

## 2. Deal three genuinely different directions

When the look is open, propose **three distinct directions** so consecutive projects never converge on one template. Vary them across material, typography character and hero architecture, never three color tints of the same layout:

| Axis | Examples of real contrast |
|---|---|
| **Surface & material** | Warm editorial paper, crisp technical grid, tactile dark instrument, high-contrast Swiss poster, quiet utilitarian canvas |
| **Typography character** | Editorial serif + humanist sans, geometric grotesk + mono tabular numerals, expressive display + clean body |
| **Hero architecture** | Full-bleed art-directed photo, split product-live preview, typographic statement with anchored action, framed interactive workbench |
| **Density & rhythm** | Generous gallery whitespace vs. dense high-information cockpit |

Name each direction in 2–4 words, state its palette role, type pairing, hero structure and the one signature detail that ties it to this product. Recommend one and ask the user to pick (unless they asked you to decide).

## 3. Build a 3-layer token system (`DESIGN.md` / `:root`)

If the project already has a design system, work through its tokens. For greenfield work, declare a `DESIGN.md` (or `:root` tokens) in three layers before building components:

1. **Primitive tokens:** raw palette steps (prefer `oklch()` for perceptually uniform ramps), font stacks, spacing base (`4px` or `8px`), radius scale, shadow levels, motion durations and easing curves.
2. **Semantic tokens:** `--bg-canvas`, `--bg-surface`, `--bg-elevated`, `--text-primary`, `--text-secondary`, `--text-muted`, `--border-subtle`, `--border-strong`, `--accent-primary`, `--accent-hover`, `--status-success/warning/danger`.
3. **Component tokens (only where needed):** button height/radius, input border/focus ring, card padding.

For tools that share `DESIGN.md`, follow the [Google format spec](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md) (Apache-2.0). Put exact values in YAML and explain their use in Markdown. See [Atmospheric Glass](https://github.com/google-labs-code/design.md/blob/main/examples/atmospheric-glass/DESIGN.md) for component aliases that reference shared tokens.

## 4. Keep the bans, drop fixed recipes

External catalogs (such as UI/UX Pro Max's palettes/pairings, Hallmark's 50 material themes, Taste Skill's directions or Awesome DESIGN.md's references) are **starting vocabularies**, not fixed templates. Never apply the same font (e.g., Inter or Geist), radius or dark-purple palette to every project. Every token you ship should trace back to this product's job and brand.

Synthesized from Hallmark, Taste Skill, Impeccable, UI/UX Pro Max and Awesome DESIGN.md.
