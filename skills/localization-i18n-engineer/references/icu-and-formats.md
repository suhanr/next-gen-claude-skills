# ICU, Intl and RTL snippets

## Contents
- ICU MessageFormat
- Intl APIs
- hreflang
- RTL CSS
- Locale file layout

## ICU MessageFormat
```text
{count, plural, =0 {No messages} one {# message} other {# messages}}
{gender, select, female {She replied} male {He replied} other {They replied}}
{rank, selectordinal, one {#st} two {#nd} few {#rd} other {#th}}
{n, number, ::currency/USD}  {d, date, ::yyyyMMMd}
```
Always include `other`. Translators may need extra categories (`few`, `many`) that English does not use.

## Intl APIs
```js
new Intl.NumberFormat("bn-BD").format(1234567.5);                       // Bengali digits and grouping
new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(1234.5);
new Intl.DateTimeFormat("de-DE", { dateStyle: "long", timeZone: "Europe/Berlin" }).format(new Date());
new Intl.RelativeTimeFormat("es", { numeric: "auto" }).format(-1, "day");  // "ayer"
new Intl.ListFormat("en", { type: "conjunction" }).format(["A", "B", "C"]); // "A, B, and C"
new Intl.PluralRules("ar").select(3);                                   // "few"
[...new Intl.Segmenter("bn", { granularity: "grapheme" }).segment("বাংলা")].length;
["ä", "z", "a"].sort(new Intl.Collator("sv").compare);                  // Swedish: z before ä
```

## hreflang
```html
<link rel="alternate" hreflang="en" href="https://example.com/en/page/">
<link rel="alternate" hreflang="bn" href="https://example.com/bn/page/">
<link rel="alternate" hreflang="x-default" href="https://example.com/en/page/">
```
Each language version must link to all others (reciprocal) and to itself. Set `<html lang="bn">` and translate `title` and `meta description`.

## RTL CSS
```css
html[dir="rtl"] { direction: rtl; }
.card { margin-inline-start: 1rem; padding-inline: 1rem 2rem; text-align: start; border-inline-start: 4px solid; }
.icon-arrow { transform: scaleX(var(--dir, 1)); }   /* set --dir: -1 under [dir="rtl"] */
```
Numbers, Latin brand names and code remain LTR inside RTL text: use `<bdi>` or `unicode-bidi: isolate` for user-generated snippets.

## Locale file layout
```text
locales/
├── en.json      # source of truth
├── bn.json
└── ar.json
```
```json
{ "checkout": { "pay_button": "Pay {amount}", "items": "{count, plural, one {# item} other {# items}}" } }
```
CI: `python3 scripts/check_locales.py locales --source en`.
