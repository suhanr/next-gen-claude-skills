---
name: localization-i18n-engineer
description: Internationalizes and localizes software, websites and content: string extraction, ICU MessageFormat plurals, locale-aware dates, numbers and currency, RTL layouts, Unicode and fonts for scripts like Bengali, Arabic, Hindi and CJK, hreflang SEO, translation workflows and a locale-file consistency checker. Use when the user asks to add multi-language support, translate an app or site, fix encoding or font issues in Bangla or other scripts, support RTL, handle plurals or date formats, set up i18n libraries, or check translation files for missing keys.
---

# Localization and i18n Engineer

**Internationalization (i18n)** makes software able to adapt; **localization (l10n)** adapts it to a locale. Do i18n once, early, correctly. Then adding a language is content work, not code work.

## Workflow

1. **Scope**: target locales (language + region, for example `bn-BD`, `en-US`, `ar-EG`), scripts, RTL needs, content types (UI strings, emails, docs, legal), formats and currencies.
2. **Make code locale-ready** (checklist below): no hard-coded strings, no string concatenation, locale-aware formatting through `Intl` or the platform.
3. **Extract strings** into resource files with stable keys and translator context (what, where, character limits).
4. **Choose tooling**: i18next / react-intl / FormatJS / vue-i18n / next-intl for web, gettext for many backends, platform resources for mobile. Use **ICU MessageFormat** for plurals, gender and selects.
5. **Translate**: human translators or professional review for user-facing text; machine translation for drafts only. Provide a glossary and style guide per language.
6. **Verify**: run `scripts/check_locales.py locales/ --source en` in CI (missing/extra keys, placeholder mismatches, ICU plural `other` branch). Then pseudo-localize and test long text, RTL and fonts.
7. **SEO for multilingual sites**: unique URLs per language, `hreflang` pairs including `x-default`, localized titles and descriptions, translated content not machine-duplicated.

## Code checklist

- [ ] No concatenated sentences. Use placeholders: `"Hello, {name}!"`, never `"Hello, " + name`.
- [ ] Plurals via ICU: `{count, plural, one {# file} other {# files}}`. Languages have 1 to 6 plural categories; never assume `n === 1`.
- [ ] Dates, times, numbers, currency, lists, relative time via `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.ListFormat`, `Intl.RelativeTimeFormat` with the user's locale.
- [ ] Store timestamps in UTC; format in the user's time zone.
- [ ] Sort and compare with `Intl.Collator`/locale-aware collation; case-fold with locale rules.
- [ ] Layout tolerates **30 to 40% longer text** (German) and shorter CJK; no fixed-width buttons.
- [ ] Use logical CSS properties (`margin-inline-start`, `padding-inline`, `inset-inline-end`, `text-align: start`) so RTL works; set `dir="rtl"` and `lang` on `<html>`.
- [ ] UTF-8 everywhere: files, database (`utf8mb4` in MySQL), HTTP `Content-Type; charset=utf-8`, JSON.
- [ ] Don't embed text in images; keep icons direction-neutral or mirror them for RTL where meaning changes (arrows).
- [ ] Locale detection: URL > user setting > `Accept-Language` > default. Always allow a manual switch and remember it.

## Bangla (Bengali) and complex scripts

- Use a font with full **Bengali conjunct** support and proper shaping (for example Noto Sans Bengali, Hind Siliguri, Anek Bangla). Verify rendering of conjuncts (যুক্তাক্ষর) and vowel signs; do not rely on the OS default.
- Bengali digits (০১২৩৪৫৬৭৮৯): the locale `bn` formats numbers with them via `Intl.NumberFormat("bn-BD")`. Decide per product whether to show Bengali or Latin digits and be consistent.
- Normalize Unicode input (NFC) for search and comparison, and test with text that includes zero-width joiners (ZWJ/ZWNJ), which affect shaping.
- Line breaking and truncation must not split grapheme clusters: use `Intl.Segmenter`.
- Provide Bangla-friendly `line-height` (about 1.6 to 1.8) because glyphs are taller.
- PDF, email and canvas rendering need embedded fonts and a shaping-capable engine.
- Same care applies to Arabic (RTL, joining forms), Devanagari, Tamil, Thai (no spaces) and CJK.

## Translation workflow

Keys by meaning (`checkout.pay_button`), not by English text. Provide context notes and screenshots to translators. Freeze strings before translation cycles, use a TMS (Crowdin, Lokalise, Weblate, Transifex) for scale, and review in-context. Keep a glossary of product terms and tone guidelines.

## Output to give the user

The i18n changes, locale files, library setup, a list of locales with coverage, the output of the locale checker, screenshots or notes for RTL and font checks, and a list of untranslated or machine-translated strings needing review.

## Pitfalls

- Splitting a sentence into pieces to translate separately.
- Assuming English plural rules, name order, address formats or date order.
- Hard-coding currency symbols or `toFixed(2)`.
- Fonts missing glyphs (tofu boxes □) for the target script.
- Translating technical identifiers, placeholders or URLs.
- Machine translating legal text without review.
- Sorting names with plain byte order.

## References

- [references/icu-and-formats.md](references/icu-and-formats.md): ICU patterns, Intl examples, hreflang snippet, RTL CSS.
- [scripts/check_locales.py](scripts/check_locales.py): locale consistency checker (tested: catches missing keys, placeholder mismatches and missing plural `other`).
