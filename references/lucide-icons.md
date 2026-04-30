# Lucide Icons — Usage Reference

**Source:** Lucide — https://lucide.dev (open-source fork of Feather, ~1500+ icons, MIT license)
**Strict rule for this skill: Lucide is the only icon set. Emojis are forbidden as UI.**

---

## Why Lucide and not emojis

Emojis fail every bar that matters for interface work:

| Concern | Emoji | Lucide |
|---|---|---|
| Visual consistency across platforms | Renders differently on Apple, Windows, Android, web | Identical SVG everywhere |
| Color control | Locked to platform's emoji font color | Inherits `currentColor`, fully themeable |
| Sizing | Distorts at non-emoji sizes | Crisp at any size, vector-perfect |
| Accessibility | Screen-reader output is platform-dependent and often nonsensical (e.g., "broken-heart" read as "💔") | Pair with `aria-label` for explicit semantics; default state is silent (decorative) |
| Brand fit | None — emojis are generic | Stroke weight, geometry can match brand voice |
| Stroke weight | Can't change | `stroke-width="1.5"` to `"2.5"` adjusts personality across the whole set |
| Visual weight in dense UI | Inconsistent — some emojis are heavy decorative blobs that overpower text | Designed for parity with type |

**Cited evidence (Universal Design 4a + 4d):** emojis fail "describable in instructions" — saying "click the 📁 icon" doesn't survive translation, transcription, or screen readers. Saying "click the Lucide `folder` icon" does.

---

## Sizing scale

Pick a system and use it consistently.

| Use case | Icon size | Container size (if any) |
|---|---|---|
| Inline with body text | 14–16px | None — align optically with text x-height |
| Inline with labels / small UI | 12px | None |
| Standard buttons | 16px | 32×32px hit area minimum (mobile: 44×44 — Universal Design 7c) |
| Standalone icon buttons | 18–20px | 36–40×40px container |
| Sidebar nav | 18–20px | 24×24 or 28×28 |
| Empty states / hero icons | 32–48px | None (use sparingly) |
| Status pills | 12px | Inside the pill |
| Notification badges | Don't put icons inside badges — use the badge for count only |

---

## Stroke weight

Lucide ships at `stroke-width="2"` (default). Adjust globally based on brand voice — never per-icon (mixing weights breaks the system).

| Stroke | Feel | Use case |
|---|---|---|
| 1.25 | Delicate, editorial, premium | Lifestyle / consumer apps with thin display type |
| 1.5 | Refined, modern, neutral | SaaS dashboards with humanist sans body type |
| 2 (default) | Sturdy, balanced | Dev tools, enterprise admin, dense data UI |
| 2.5 | Bold, technical, attention-grabbing | Trading terminals, ops dashboards where icons compete with chart density |

**For Lais/Lastro (Red Hat type family):** use `stroke-width="1.75"` to harmonize with Red Hat Display's heavier-but-modern character.

---

## Common semantic mappings

When a recurring concept needs an icon, prefer these defaults — pick one *per concept* and use it everywhere across the product (consistency beats variety):

| Concept | Lucide icon | Notes |
|---|---|---|
| Success / done | `check-circle` or `check` | `check` for inline, `check-circle` for status pills |
| Warning | `alert-triangle` | Always pair with yellow/amber semantic token |
| Error / critical | `x-circle` or `alert-octagon` | `x-circle` is gentler; `alert-octagon` for system-critical |
| Info / informational | `info` (filled circle with i) | Pair with blue token |
| Pending / waiting | `clock` | Avoid `loader-2` for static pending — that's for active spinners |
| Loading (animated) | `loader-2` with `animate-spin` | Don't use for any non-loading state |
| Add / create | `plus` | `plus-circle` only when emphasizing the affordance |
| Remove / dismiss | `x` | Always 12–14px in tags, 16–20px in modals |
| Search | `search` | Never `zoom-in` — that's for actual zoom UI |
| Filter | `filter` or `sliders-horizontal` | `sliders-horizontal` when filters are multi-axis ranges |
| Sort | `arrow-up-down` (default), `arrow-up`, `arrow-down` (active) | The active state must show direction |
| Settings | `settings` | Never use the gear emoji or `cog` (deprecated alias) |
| User profile | `user` (single), `users` (multiple) | Never use the head-silhouette generic icon — Lucide's is fine |
| Folder | `folder` (closed), `folder-open` (active/selected) | |
| File / document | `file`, `file-text` (with content), `file-spreadsheet`, `file-image` | Match the type when known |
| Edit | `pencil` or `edit-3` | `edit-3` is the trimmed pencil; pick one and stick with it |
| Delete | `trash-2` | Never `trash` (the bin without lid feels lighter; `trash-2` reads better at small sizes) |
| Copy | `copy` | Always pair with toast on success |
| Download | `download` | |
| Upload | `upload` or `cloud-upload` | `cloud-upload` only when the destination is cloud-explicit |
| External link | `external-link` | Required by Universal Design 3e — tells users they're leaving the app |
| Expand / collapse | `chevron-down`/`chevron-up` (accordion), `chevron-right`/`chevron-left` (drilldown) | |
| Menu / kebab | `more-horizontal` (top bar), `more-vertical` (table cells) | |
| Hamburger menu | `menu` | Only when desktop also has the same menu (mobile-only) |
| Calendar / date | `calendar` | `calendar-days` when emphasizing day selection |
| Notification | `bell` (default), `bell-ring` (active state) | |
| Help / docs | `help-circle` | Never `?` as a custom char — use the icon |
| AI / sparkle | `sparkles` | Use for AI-generated content indicators only — overuse devalues it |

**Empirical rule:** if you find yourself reaching for an emoji because Lucide doesn't have the exact concept, the answer is almost never "use the emoji." Either:
1. The concept can be expressed with a Lucide icon at a different abstraction level (e.g., "celebration" → `sparkles` or just text + color);
2. The concept doesn't need an icon — use a label;
3. The concept is product-specific and deserves a custom SVG (e.g., a Lais-specific brand glyph).

---

## Accessibility

Every interactive icon-only button needs an `aria-label`. Decorative icons next to text should be `aria-hidden="true"`.

```tsx
// Icon-only button
<button aria-label="Delete row">
  <Trash2 size={16} aria-hidden="true" />
</button>

// Icon + label (icon is decorative)
<button>
  <Trash2 size={16} aria-hidden="true" />
  <span>Delete</span>
</button>
```

Universal Design Principle 4 (Perceptible Information) guideline 4a: redundant presentation. Don't use an icon as the *only* signal — pair with text or `aria-label`.

---

## When to *not* use an icon

- If removing the icon doesn't lose meaning, remove the icon. (Dammyjay93 interface-design skill — this rule is non-negotiable.)
- In dense table cells, prefer text labels over icons unless space is genuinely tight. Recognition (icon) beats recall (text) only after the user knows what the icon means; new icons fail this.
- Don't decorate buttons with icons just to fill space. Empty space is design.

---

## Custom icons

When Lucide doesn't have what's needed:
1. Create the SVG at 24×24 viewBox, 2px stroke, `currentColor`, square caps and joins (matches Lucide conventions).
2. Bundle in `assets/icons/` of the project.
3. Document in the project's `system.md` why this custom icon exists and what it represents.

---

## Citation format in reviews

> *"Status column uses 🟢/🟡/🔴 emojis — replace with Lucide `check-circle` / `alert-triangle` / `x-circle` at 12px inside Carbon-style status pills. This satisfies Universal Design 4a (redundant presentation) and 4d (describable elements). Lucide ref: https://lucide.dev/icons"*
