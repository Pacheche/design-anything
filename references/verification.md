# Verification and pre-ship checklist

Never claim a design looks good from source code alone. Verify both the static Floor and the rendered pixels.

## 1. Run the static Floor check

```bash
python3 <skill folder>/scripts/design_check.py <files or folders>
```

(On Windows, use `py`.) Exit `0` means no Floor violations found; exit `1` lists concrete `file:line` findings to fix before shipping. It checks mechanical rules (such as `transition: all`, layout-property animations, `100vw`, `overflow-x: hidden` on root, literal colors outside token declarations, blocked paste, missing `:focus-visible` or `prefers-reduced-motion`). Zero hits never replaces looking at the render.

## 2. Render and inspect in a real browser

Use Playwright CLI (`playwright-cli`), or whatever browser tool is available in the environment, to capture and inspect the actual rendered output:

1. **Desktop (`1280×800` and `1440×900`):** verify first-screen composition (headline, value sentence, primary CTA and lead visual visible without awkward cropping), container cap on wide screens, visual balance, image sharpness and font loading (`document.fonts.ready`).
2. **Mobile (`390×844`):** verify zero horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`), readable body type, clean image crops and tap targets ≥ 44×44 px.
3. **Interactive states:** exercise keyboard `Tab` order and `:focus-visible` rings, open/close menus and modals, test form validation/error states, and toggle `prefers-reduced-motion: reduce` plus dark mode if supported. In dark mode, confirm raised surfaces stay distinguishable without their shadows and measure text and button contrast on the final blended colors.
4. **No console or asset errors:** confirm zero broken images (`naturalWidth > 0`), zero failed font loads and zero uncaught runtime errors.

If no browser or renderer is available in the environment, explicitly list every visual and runtime check under `Not checked:` in your handoff.

### When the render is correct but not good enough

Do not restyle everything at once. Name the three weakest things in the screenshot, fix only the worst, and capture the same viewport again. Look at both images side by side and keep the change only if the new one is clearly better for the task; otherwise undo it. After two rounds without a visible gain, stop polishing: the problem is the composition, the content or the direction, so go back to that.

## 3. Final anti-slop pass

After the build passes visual verification, optionally run `unslop-anything` in **detect** mode (or full pass on heavy redesigns) to catch any residual generic AI patterns in copy, chrome or code.
