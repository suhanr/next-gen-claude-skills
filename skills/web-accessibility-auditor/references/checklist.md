# WCAG 2.2 AA working checklist

## Contents
- Perceivable
- Operable
- Understandable
- Robust
- Code patterns
- Tooling

## Perceivable
- [ ] 1.1.1 Images, icons and charts have text alternatives (or are marked decorative).
- [ ] 1.2.x Video has captions; audio has transcripts; important video has audio description.
- [ ] 1.3.1 Structure and relationships are in the markup (headings, lists, labels, table headers).
- [ ] 1.3.5 Inputs about the user use `autocomplete` tokens.
- [ ] 1.4.1 Color is not the only way to convey information.
- [ ] 1.4.3 Text contrast ≥ 4.5:1 (3:1 for large text). 1.4.11 UI and graphics ≥ 3:1.
- [ ] 1.4.4 / 1.4.10 Page works at 200% text zoom and 320 CSS px width without 2D scrolling.
- [ ] 1.4.12 Content survives increased text spacing. 1.4.13 Hover/focus content is dismissible, hoverable, persistent.

## Operable
- [ ] 2.1.1 All functionality works with a keyboard; 2.1.2 no keyboard traps.
- [ ] 2.4.1 Skip link or landmarks; 2.4.2 meaningful `<title>`; 2.4.3 logical focus order.
- [ ] 2.4.4 Link purpose is clear ("Read the pricing guide", not "click here").
- [ ] 2.4.7 Focus is visible; **2.4.11 (new) focused element is not entirely hidden** by sticky UI.
- [ ] 2.5.1 Gestures have single-pointer alternatives; **2.5.7 (new) dragging has an alternative**.
- [ ] **2.5.8 (new) targets ≥ 24×24 CSS px** (or adequate spacing).
- [ ] 2.2.1 Time limits adjustable; 2.2.2 moving or auto-updating content can be paused.
- [ ] 2.3.1 No content flashes more than 3 times per second.

## Understandable
- [ ] 3.1.1 `lang` on the page; 3.1.2 language of parts.
- [ ] 3.2.x Predictable: no unexpected context change on focus or input; **3.2.6 (new) help is in a consistent place**.
- [ ] 3.3.1 / 3.3.3 Errors are identified in text with suggestions.
- [ ] 3.3.2 Labels or instructions are provided.
- [ ] **3.3.7 (new) redundant entry avoided**; **3.3.8 (new) authentication does not require a cognitive test** (allow paste, password managers, passkeys).

## Robust
- [ ] 4.1.2 Name, role, value are exposed for custom controls.
- [ ] 4.1.3 Status messages are announced without moving focus.
(4.1.1 Parsing was removed in WCAG 2.2.)

## Code patterns
```html
<!-- Accessible icon button -->
<button type="button" aria-label="Close dialog"><svg aria-hidden="true" focusable="false">…</svg></button>

<!-- Form field with hint and error -->
<label for="email">Email</label>
<input id="email" type="email" autocomplete="email" aria-describedby="email-hint email-err" aria-invalid="true">
<p id="email-hint">We'll send a receipt here.</p>
<p id="email-err" role="alert">Enter an email like name@example.com.</p>

<!-- Skip link -->
<a class="skip" href="#main">Skip to content</a>

<!-- Live status -->
<div role="status" aria-live="polite">3 results found</div>
```
```css
:focus-visible { outline: 3px solid #1a73e8; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
.visually-hidden { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
```

## Tooling
- Automated: axe-core / `@axe-core/playwright`, Lighthouse, Pa11y, `eslint-plugin-jsx-a11y`.
- Manual: keyboard only, NVDA + Firefox/Chrome, VoiceOver + Safari, TalkBack, browser zoom 200%, Windows High Contrast / forced colors.
- Contrast: `scripts/contrast.py`, browser devtools color picker.
- In CI: run axe on key pages and fail on new serious/critical violations.
