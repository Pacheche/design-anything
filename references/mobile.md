# Mobile app design (iOS, Android, React Native / Expo, Flutter)

Mobile apps fail when agents ship a shrunk web dashboard inside a phone frame. Respect native ergonomics and platform conventions first.

## 1. Platform fit

- **iOS (HIG):** native navigation stack and large titles, bottom tab bar (3–5 tabs max), sheets/modals with drag handles, SF Symbols (or matching single-weight system icons), translucent materials only where native, subtle haptics on state changes.
- **Android (Material 3):** edge-to-edge layout with proper window insets, top app bar + bottom navigation bar or rail on tablets, Material tonal elevation instead of heavy web drop shadows, ripple feedback, predictive back support.
- **Cross-platform (React Native / Expo / Flutter):** centralize all tokens in one theme module (`colors`, `spacing`, `typography`, `radius`, `elevation`, `motion`); adapt platform-specific navigation, pickers and safe areas instead of forcing identical custom chrome on both OSes.

## 2. Ergonomics and legibility

- **Touch targets:** minimum `44×44 pt` (iOS) / `48×48 dp` (Android) with at least `8 pt/dp` spacing between adjacent interactive controls.
- **Thumb zone:** place primary actions and frequent navigation in the bottom third of the screen; reserve the top bar for context, back navigation and low-frequency overflow actions.
- **Selection is not action:** a tab bar's pill, underline, dot or expanding label says "you are here"; a raised center button does something or opens actions. Give them different shapes, never let the action button take the selected state, and keep labels visible unless every icon is unmistakable. The indicator follows the current route, including after Back or a deep link.
- **Safe areas & keyboard:** always respect top status bar / notch / Dynamic Island, bottom home indicator and on-screen keyboard (`KeyboardAvoidingView` / `imePadding`); never pin a primary CTA where the keyboard or system gesture bar covers it.
- **Typography & Dynamic Type:** minimum `15–17 pt` body text, `11–12 pt` floor for auxiliary captions; support OS font scaling without clipping buttons or overlapping rows.

## 3. Avoid web-slop on mobile

- No hover-dependent interactions (tooltips on hover, hidden row actions that only appear on hover).
- No cramped multi-column web tables on a 390 px screen: recompose as stacked cards or scannable list rows with clear primary/secondary hierarchy.
- No marketing hero banners or decorative empty padding inside an **Operate** app screen: open directly into the user's current task and data.
- Test on both a real-size narrow viewport (`375–390 pt`) and a large/tablet viewport, in light and dark mode, with real long strings and offline/empty/error states.
