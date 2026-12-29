# Working from references, screenshots, Figma and Stitch

## 1. Learning from public references without copying a brand

Studying strong interfaces sharpens taste; pasting one product's identity onto another creates a knockoff.
- Study **3–5 references** for specific mechanisms (grid proportion, type scale, spacing rhythm, card anatomy, navigation structure) rather than cloning a single famous site.
- Translate observed principles into the current project's own palette, typography, brand voice and real content.
- If asked to explain how an existing site's effect or layout works, inspect its DOM, computed styles and interaction states (or measure from the screenshot when no browser is available) and separate observed mechanics from inference.
- If the user asks for a reusable visual language, deliver an editable HTML canvas with tokens mapped to their roles, typographic specimens and isolated components or motion examples. Mark each value as measured from rendered styles, pixels or frames, or as estimated. Test the rules by making a new piece with original content and assets. Inspired by [extract-taste](https://github.com/ibelick/skills/tree/main/skills/extract-taste) (MIT).

## 2. Authorized screenshot-to-code or URL reconstruction

Use only when the user owns the design, has explicit permission to reproduce it, or asks for a faithful Figma-to-code implementation:
1. Extract layout grid, spacing rhythm, type hierarchy, surface tokens and interactive states before writing components.
2. Map every visual value to the project's existing tokens and component primitives where possible (avoid duplicating components that already exist).
3. Compare the built result side by side against the reference at the **exact reference viewport** AND at a **narrow mobile viewport (`390px`)**.
4. Verify real interactive states (focus, hover, scroll, errors, keyboard navigation) that a static screenshot cannot show.

For recreating an authorized live site as a standalone Next.js/web app, inspect real assets, fonts and breakpoints in the browser rather than guessing from a single full-page capture; never bypass paywalls, auth walls or anti-bot gates.

## 3. Optional tool integrations

### Figma
- When a Figma link or MCP is available, inspect variables/tokens, auto-layout rules, component variants and text styles directly instead of eyeballing screenshots.
- Flag any Figma frame that lacks mobile breakpoints, focus states or error states and resolve them with the project's tokens.

### Google Stitch MCP (`stitch-skills`)
- Optional external workflow when the user has configured the Stitch MCP server (`https://stitch.googleapis.com/mcp`) with their own API key or OAuth.
- Use Stitch to explore screens and hand them off to code. The optional Apache-2.0 Stitch skills can work from local files: [`/extract-design-md`](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-design/skills/extract-design-md) drafts a `DESIGN.md` from existing frontend source, and [`/enhance-prompt`](https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/enhance-prompt) expands a rough UI idea with screen structure and project tokens before generation.
- Never assume Stitch MCP is installed or ask the user to paste API keys into chat or git; fall back to local HTML/CSS or framework prototyping when Stitch is absent.

### Uizze MCP (`uizze/uizze`, optional)
- Optional external library (`https://uizze.com/mcp`) for browsing real-world web and iOS product screens and design packs. Never block local design work on an account or paid MCP connection.

### OpenUI (`openui.lol`, optional)
- Searchable gallery of real app screens and flows, with an MCP connection; it needs an account and has paid plans. Use it to compare how several products solve the same step, then design your own answer. Skip it when the user has no account.

### OpenDesign (`nexu-io/open-design`, optional)
- Optional open-source, local-first collaborative AI design workspace (Apache-2.0) for building and reviewing prototypes, websites, apps, dashboards, slides and motion with a team on a shared design system.

Synthesized from Taste Skill, Awesome DESIGN.md, Jakub Krehel's `build-design` & `explain-interface`, AI Website Cloner and Google Stitch Skills.
