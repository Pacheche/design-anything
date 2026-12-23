# Websites, landing pages and editorial redesigns

## 1. Build from the job

Every category has a natural climax: a booking page books, a shop sells, a tool demonstrates, a newsletter subscribes. Put the primary action where the visitor expects it and end the page on it; do not tack a generic email signup onto every page.

When the page's job is to let people read, browse or work, put the content, search or main controls in the first viewport. Reserve a marketing hero for pages whose opening needs to explain or demonstrate an offer. See [Gemini Frontend Design](https://github.com/google-gemini/demolab/tree/main/skills/gemini-frontend-design) (Apache-2.0).

## 2. Conversion-ready landing structure (optional blueprint)

For a single-goal marketing or product landing page, cover the buyer's real questions in order (drop any block that lacks real evidence):

1. **Hero (fits in `1280x800`):** specific headline stating the outcome, one supporting sentence, primary CTA, and real visual proof (live product shot, photo or interactive demo). Keep hero copy tight (~80 words max on the first screen).
2. **Problem → Solution:** contrast the current friction with how this product removes it.
3. **How it works:** 3–4 concrete steps tied to real screens or outputs.
4. **Proof / Cases:** real screenshots, real metrics with source, real quotes with permission. Never invent numbers, logos or testimonials.
5. **Objections & FAQ:** answer the real blockers (pricing, setup time, compatibility, cancellation, privacy).
6. **Final CTA:** restate the action cleanly with risk reversal only when real.

Treat strict visual opinions from external landing frameworks (such as banning all gradients, forbidding italics, or requiring a word-by-word scroll tagline) as **opt-in style choices**, never universal rules.

## 3. Photography-led editorial sites

When the brief calls for an editorial or photography-driven feel:
- Choose the hero around the lead photograph: full-bleed only when the crop leaves clean space for legible copy; otherwise use a split, framed figure or text-led layout.
- Art-direct the mobile crop separately and verify text contrast against the actual pixels of the image (use a localized scrim where needed, never muddy the whole photo).
- Give every image a role and verify its licence; use hairline diagrams when explaining a mechanism.
- Keep native scrolling unless an experience genuinely demands custom scroll behavior.

## 4. Redesigning an existing site (inventory first)

Before changing a single layout on a live or existing site:
1. Inventory every existing route, section, form, interactive state, analytics hook, SEO metadata, legal link and accessibility landmark.
2. Preserve all working functionality, real content and approved brand decisions.
3. After the visual rebuild, verify every inventoried journey still works end to end.

## 5. Pre-launch essentials

Check responsive behavior (`390px`, `768px`, `1280px`, `1920px`; cap and center the container so wide screens grow gutters instead of stretching line lengths), real form states (idle, submitting, success, validation error), 404 page, title/meta description, Open Graph tags and meaningful `alt` text.

For a public site also check what visitors and crawlers meet outside the hero. Skip any item that does not apply and say why:

- **Found:** unique title and description per page, canonical URL, `sitemap.xml`, a `robots.txt` that does not block public pages, structured data that matches visible content, favicon, no broken links, HTTPS redirect. Write pages around what customers actually search for, one intent per page.
- **Reached:** contact details that work, forms with spam protection and a confirmation state, analytics that records the primary action. Ownership of the business profile and Search Console sits with the client.
- **Lawful:** privacy and terms pages that describe the real data flows. If consent is needed, load trackers only after it, make rejecting as easy as accepting, leave boxes unchecked, and keep marketing consent separate from the terms. Legal text needs a qualified review.

This is a check, not a feature list. Do not add a testimonial section, language picker, social buttons, dark mode or back-to-top button because a list says every site has one.

### Search-led sites

When search is a main source of visitors, settle the page map before the visual design:

1. Collect queries from the client's Search Console, a keyword planner or real customer questions. Keep the source, country and date.
2. Group them by intent and assign one page per intent. Merge pages that would compete for the same query.
3. Give each page one clear `h1`, ordered subheadings, a direct answer near the top and links to the next decision.
4. Prefer HTML delivered with its content, so it can be read without waiting for scripts.
5. After launch, confirm that key pages are indexed and compare impressions and clicks over equal periods. A perfect audit score or a promised first place is not a result.

### Pricing tables

Help people choose. Show the amount charged, the billing period, taxes or fees and what changes between plans in the same order. Highlight a plan only with a reason you can state ("for teams of 5–20"). A per-day equivalent never replaces the amount charged. Do not add a decoy plan built to lose, an anchor plan nobody can buy, or a "Most chosen" label without data.

Synthesized from Hallmark, Elaya's landing-page-design and Editorial Taste.
