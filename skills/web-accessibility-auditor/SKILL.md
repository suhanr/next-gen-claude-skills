---
name: web-accessibility-auditor
description: Audits and fixes web accessibility against WCAG 2.2 AA, covering semantic HTML, keyboard and focus, color contrast, forms, ARIA, screen readers, motion, zoom and reflow, with a contrast checker and an automated plus manual test plan. Use when the user asks for an accessibility or a11y audit, WCAG or ADA/EAA/Section 508 compliance, screen reader support, keyboard navigation fixes, color contrast checks, accessible forms or modals, or to make a site accessible.
---

# Web Accessibility Auditor

Accessibility is about **people being able to perceive, operate and understand** your site. Automated tools catch roughly a third of issues, so combine them with manual checks. Fix root causes in HTML first and use ARIA only when native elements cannot do the job.

## Workflow

1. **Scope**: pages and key user flows (sign-up, checkout, search), target standard (WCAG 2.2 AA is the usual baseline), supported assistive tech (NVDA/JAWS on Windows, VoiceOver on macOS/iOS, TalkBack on Android).
2. **Automated pass**: run axe-core (browser extension, `@axe-core/playwright`, or CLI) and Lighthouse. Treat results as leads, not a verdict.
3. **Manual keyboard pass**: unplug the mouse. Tab through every flow; check order, visible focus, no traps, Esc closes dialogs, Enter/Space activate controls.
4. **Screen reader spot-check**: landmarks, headings outline, link/button names, form labels and errors, live-region announcements.
5. **Visual checks**: contrast (`scripts/contrast.py`), 200% zoom and 320 px reflow without horizontal scroll, text spacing, reduced motion, dark mode and forced-colors.
6. **Report** findings with WCAG criterion, severity, location, evidence, and a concrete code fix ([references/checklist.md](references/checklist.md)).
7. **Fix and retest**; add automated checks to CI so regressions are caught.

## Contrast tool

```bash
python3 scripts/contrast.py "#777777" "#ffffff" --suggest
# contrast 4.48:1 ... normal text AA FAIL ... suggestion: use #767676
```
Thresholds: normal text 4.5:1, large text (≥ 24 px, or ≥ 18.66 px bold) 3:1, UI components and focus indicators 3:1.

## The highest-impact fixes

1. **Use semantic HTML**: `button` for actions, `a href` for navigation, real `h1…h6` outline, `ul/ol`, `table` with `th scope`, landmarks (`header nav main footer`). 
2. **Every control has an accessible name**: visible `label` tied via `for/id`; icon buttons get `aria-label`; images get meaningful `alt` (or `alt=""` if decorative).
3. **Visible focus** that is not obscured: never `outline: none` without a replacement; WCAG 2.2 requires focused items not be hidden by sticky headers (2.4.11).
4. **Keyboard operability** for every interaction, including custom widgets, menus and drag-and-drop (provide a non-drag alternative, 2.5.7).
5. **Forms**: label, hint, error text linked with `aria-describedby`, `aria-invalid`, don't rely on color alone, `autocomplete` tokens, don't make users re-enter data (3.3.7), avoid cognitive-test-only login (3.3.8).
6. **Target size**: at least 24×24 CSS px (2.5.8) and ideally 44×44 on touch.
7. **Dialogs**: `role="dialog"` (or native `<dialog>`), `aria-modal`, label, focus moves in, trapped, returns to trigger on close.
8. **Dynamic updates**: use `aria-live="polite"` for status messages; manage focus after route changes in SPAs.
9. **Motion**: honor `prefers-reduced-motion`; no auto-playing content > 5 s without a pause control; nothing flashes more than 3 times per second.
10. **Language and titles**: `<html lang>`, unique `<title>`, `lang` on foreign phrases.

## ARIA rules of thumb

1. Use a native element if one exists. 2. Don't change native semantics. 3. All interactive ARIA widgets must be keyboard operable. 4. Don't hide focusable elements with `aria-hidden`. 5. Every interactive element needs a name. ARIA that is wrong is worse than no ARIA.

## Legal context (informational, not legal advice)

Many regions reference WCAG: the European Accessibility Act (EU), ADA case law and Section 508 (US), EN 301 549, and local laws. Confirm obligations with counsel. Provide an accessibility statement with a contact route.

## Output to give the user

A prioritized issue list (critical / serious / moderate / minor) with WCAG criterion, affected URLs, reproduction steps, and code fixes; what was tested automatically vs manually and with which tools; and what was not tested (for example real assistive-tech sessions).

## Pitfalls

- Treating a green Lighthouse score as compliance.
- `div` buttons with click handlers and no keyboard or role.
- Placeholder text as the only label.
- Color-only error or status indicators.
- Auto-focus that skips context, or focus lost after content updates.
- Fixing symptoms with ARIA instead of the HTML structure.

## References

- [references/checklist.md](references/checklist.md): WCAG 2.2 AA checklist by area with test methods and code patterns.
- [scripts/contrast.py](scripts/contrast.py): contrast ratio checker (tested: black on white = 21:1).
