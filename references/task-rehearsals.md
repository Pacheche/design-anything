# Rehearse the action before styling it

Pick the closest case. Write the intended task, visible evidence, user consequence, smallest change and repeatable check. Keep behavior fixed when comparing visual options. Use the project's tokens and test both themes, large text and the narrowest supported width.

## Sign in and recover

Separate account creation from returning access. Keep required factors, autofill and recovery. Give the submit action a specific verb. Leave the label visible after typing. Try a wrong password, slow response and two quick submits with the keyboard up. The user should know what is pending, keep safe input and reach a correction. Confirm only once after a real response.

On a phone, when provider sign-in is supported and most people use it, lead with those buttons and collapse email into one more button that opens its own step. Drop the sign-in/register tabs if the flow can tell new and returning accounts apart. Keep the actions within thumb reach and the terms and privacy links at the foot. After a successful sign-in, a "Last used" label on that provider prevents duplicate accounts; store only the provider name on the device. Check the store's current rules on which providers must be offered. Keep email first when that is what the audience uses.

## Two actions side by side

One primary per section. When sign-in sits beside sign-up, give returning users a quiet but visible button and newcomers the filled one. Name the gain when it is true: verb, product, value ("Prueba Nova gratis" says more than "Registrarse"). Keep one grammatical voice across the interface: in Spanish do not pair an infinitive ("Ingresar") with an imperative ("Prueba"), and do not mix tú, vos and usted. Prefer the shorter label when both mean the same ("Ingresar" over "Iniciar sesión"), then test the bar at 320 px.

## Steps, a detail and the way back

Open [the local simulation](../examples/step-flow.html) with a keyboard, by touch and at 320 px. It covers four moments:

- **Between steps:** keep the primary action in the same place and say where the person is ("Step 2 of 3"). If the action is pinned at the bottom, reserve its height so it never covers content, and keep it clear of the keyboard and safe area.
- **Something is missing:** put the reason beside the button ("Choose a time to continue") and link it with `aria-describedby`. Prefer `aria-disabled="true"` to `disabled` here so the button stays focusable; the handler must block the action and take the person to what is missing.
- **Choosing:** show the selection with a check and a thicker border as well as color, and reserve space for both so nothing shifts.
- **Going back:** return to the same scroll position, filters and loaded items, with focus on the item that was opened. If that item is gone, focus the nearest one or the list heading.

## Two uploads, one failure

Open [the local simulation](../examples/upload-states.html) with a keyboard and at a narrow width. It never reads files. In production state type and size limits before selection, offer a picker as well as drop, highlight a valid drag target and reset on leave. Show name, size and per-file status. Use measured bytes or an indeterminate stage. Preserve the row when switching to success. Retry only the failed file. Test cancellation, late completion after retry and server-side deduplication separately.

## Act, undo and fail

Open [the local simulation](../examples/action-states.html) with a keyboard and at 320 px. For a reversible, low-risk action, act at once and offer Undo beside the object instead of asking "Are you sure?". Keep confirmation for what cannot be undone or affects other people. Three checks decide whether it holds: a second press does not repeat the action, a server failure restores the previous state and says so, and Undo puts the item back in its original position with focus on something useful. Keep Undo available long enough for someone using a keyboard or a screen reader, and do not let a new notice remove it.

## Product and action hierarchy

Group name with category and price with the buying action. Keep fees and installments visible before commitment. Let the discount support the price. Confirm an add with the updated count. On a slow network show name, price and availability first, with reserved space for the photo; people can decide before it arrives. A short centered title can work. Give paragraphs a stable reading edge in the language direction. Use common baselines for mixed sizes and align comparable quantities by decimal or trailing edge, keeping units attached.

## Redesign a dashboard

Ask which decision the screen supports, then edit in this order: even out spacing, remove the welcome banner and decorative color, bring the frequent actions to the top, delete figures already shown elsewhere, group what belongs together, and only then add color or detail. Give a button its exact scope ("View July report", not "Create report"). Recognizable merchant or category marks can speed up scanning; keep the text label. Move side navigation to the top only when the sections are few and stable. Check that every figure and action from the original is still reachable.

## Menus and states

Keep frequent actions visible. Group related verbs, isolate destructive ones and highlight the entire hit area. Test diagonal pointer travel toward a child menu, then reverse toward a sibling. Check Escape, focus return, keyboard and touch independently. A hover delay cannot repair small touch targets.

Reflow around content breaks. Use 375, 768 and 1280 px as probes. Compare skeleton geometry with loaded content. Give empty, failed and successful states a meaningful next action. Check focus, contrast, accessible names and image alternatives. Test a compact heading, regular body weight, sentence case, tighter spacing within groups and wider horizontal button padding before changing colors. Ratios, tinted grays, shadow layers and saturation are visual experiments. Keep only changes that improve the task without sacrificing contrast or scaling.
