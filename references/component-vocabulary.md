# Component vocabulary

Half of "the AI built the wrong thing" is vocabulary. A vague word ("popup") gets a centered modal every time. Name the component and its behavior, and the model has less room to guess.

## Overlays

| Name | What it is | Use it for | Behavior to specify |
|---|---|---|---|
| Modal (dialog) | Centered window over a dimmed backdrop that blocks the page | A decision or short task that must be finished or cancelled | Native `<dialog>` or an accessible dialog; Escape closes; focus moves in and returns to the trigger; backdrop click policy stated |
| Popover | Small panel anchored to its trigger, page stays usable | Menus, pickers, extra options | Anchored placement and flip; closes on outside click and Escape; Popover API where possible |
| Tooltip | Tiny label on hover or focus | Naming an icon-only control | Delay ~300-500ms; never holds interactive content; appears on keyboard focus too |
| Toast | Brief message in a corner or edge, then gone | Confirming something happened, offering undo | Auto-dismiss 4-6s unless it has an action; does not steal focus; stacks |
| Sheet | Panel sliding from an edge, often the side on desktop | Editing or details while keeping context | Width or detents defined; drag or Escape to close; focus trapped while open |
| Drawer | Panel from the bottom on mobile, or off-canvas navigation | Mobile actions, filters, nav menus | Detents; handle; drag to dismiss; yields to inner scroll |

Names vary between systems (some call the side panel a drawer and the bottom one a sheet). Say the position and behavior along with the name.

## Other names worth using precisely

- **Segmented control** for 2-5 mutually exclusive options; a dropdown from about 6 options.
- **Combobox** when the user can type to filter a list; **select** when they only pick.
- **Command palette** (⌘K) for global search and actions.
- **Skeleton** for loading content of known shape; **spinner** only for unknown duration with no shape.
- **Empty state** with one line on how to fill it, and one action.
- **Inline validation** under the field, on blur or submit.
- **Sticky header**, **scrim** (the dim layer behind an overlay), **backdrop blur** (only when something is behind it).
- **Keycap** for shortcuts, **badge** for status, **chip** for removable or filtering tokens.

When you write a brief or a prompt for another agent, use these names plus the behavior in one line: "a modal that closes on Escape and returns focus to the trigger" leaves no room to guess.

## 16 screen transitions and navigation patterns

"Make the screen change nicely" tells the agent nothing. Name the exact transition pattern so layout, direction and state continuity are unambiguous (adapted from Fran Pradas's 16 screen-transition taxonomy):

| # | Pattern | Behavior | Best for |
|---|---|---|---|
| 1 | **Push** | Next view slides in from the right; back reverses left | List → detail hierarchy |
| 2 | **Modal / Sheet** | New task slides up from the bottom over dimmed context | Creating or editing a new item |
| 3 | **Crossfade** | Outgoing view fades out as incoming view fades in | Sibling views at the same level |
| 4 | **Tab switch** | Active indicator slides while content shifts laterally | Top-level or segmented tabs |
| 5 | **Shared element** | Tapped photo or card expands seamlessly into the detail hero | Media galleries, cards → detail |
| 6 | **Icon zoom** | Screen opens expanding from its originating icon/button | App/tool launch from a trigger |
| 7 | **Side drawer** | Navigation panel slides in from the left edge over scrim | Off-canvas navigation |
| 8 | **Card flip** | Card rotates 180° in 3D to reveal the back face | Flashcards, explanations, specs |
| 9 | **Horizontal pager** | Swipeable pages with pagination dots | Onboarding, multi-step carousel |
| 10 | **Stepper** | Multi-step flow (`Step 2/3`) with progress indicator | Checkout, signup, wizards |
| 11 | **Expanding search** | Tapping the search icon expands the input field in place | Compact app bars |
| 12 | **Dialog** | Centered confirmation modal over scrim | Destructive confirmations |
| 13 | **Drag to reorder** | Long-press lifts item and shifts siblings smoothly | Prioritized lists, playlists |
| 14 | **Swipe to delete** | Horizontal swipe reveals a red destructive action behind the row | Mail, tasks, list cleanup |
| 15 | **Split view (master-detail)** | List stays fixed on the left; selection updates detail on the right | Tablet and desktop workspaces |
| 16 | **Collapsing header** | Large hero header shrinks smoothly into a compact bar on scroll | Profiles, feeds, long detail views |
