# design-references/ — User-Curated Reference Library

This folder is **not part of the skill's core knowledge** — it's a growing library of high-quality real-world references that you (Khevin / the team) curate over time. When researching for a new project, the nng-agent skill will look here for project-relevant precedents *before* falling back to abstract principle.

The point: build a body of references over months/years that becomes more valuable than any one-shot AI guess. Mobbin screenshots, Awwwards examples, competitor flows, real interactions you've admired — anything that earned a "save this."

---

## Folder structure

```
design-references/
├── components/     — individual component references (status pills, dropdowns, kebab menus, etc.)
├── layouts/        — page-level layout references (dashboard, settings page, empty state, etc.)
├── interactions/   — motion / interaction references (drag patterns, scroll behaviors, etc.)
├── flows/          — multi-screen user-flow references (onboarding, checkout, etc.)
├── font-pairings/  — font pairings discovered in the wild not yet in the canonical 36
└── benchmarks/     — full-product benchmarks (the "we want to feel like X" references)
```

Each subfolder is a flat collection of reference entries — no deeper nesting.

---

## How to save a reference

For each reference, create a markdown file with this format. **Filename:** `YYYY-MM-DD-short-slug.md`. The date matters because design taste evolves; a reference from 2022 carries different weight than one from 2026.

```markdown
---
source: [Mobbin / Awwwards / Linear / Stripe / Vercel / direct URL / screenshot path]
url: [https://...]
domain: [SaaS dashboard / Mobile fintech / E-commerce checkout / etc.]
saved-by: [your name]
saved-at: 2026-04-30
---

# [Reference name — what is this an example of?]

**Why this is saved:** [one sentence on the specific quality being referenced]

**What to study:**
- [Specific element 1]
- [Specific element 2]
- [Specific element 3]

**Where this applies:**
- [Surface / problem / use case where this would be relevant]

**Tags:** [comma-separated — these become your filter vocabulary]

**Caveats / what NOT to copy:**
- [If part of the design is too brand-specific or context-specific to reuse, name it here]

**Local files:** [paths to any saved screenshots, e.g. `./screenshots/2026-04-30-stripe-dashboard-hero.png`]
```

---

## Tag vocabulary (start small, grow over time)

Use lowercase hyphenated tags. Don't proliferate synonyms — pick one canonical tag per concept and stick with it.

**Surface types:** `dashboard`, `settings`, `onboarding`, `empty-state`, `error-state`, `pricing`, `checkout`, `marketing-site`, `auth`, `profile`, `data-table`, `filters`, `search`.

**Domains:** `fintech`, `saas-b2b`, `e-commerce`, `developer-tools`, `ai-product`, `social`, `productivity`, `health`, `education`, `real-estate`, `travel`.

**Qualities:** `density-high`, `density-low`, `editorial`, `technical`, `warm`, `cold`, `playful`, `serious`, `enterprise-polished`, `consumer-friendly`.

**Components:** `tags-pills`, `status-indicators`, `kebab-menu`, `combobox`, `command-palette`, `date-picker`, `multi-select`, `bento-grid`, `card-stack`, `sidebar-nav`, `top-nav`, `breadcrumbs`, `tabs`, `accordion`, `inline-edit`.

**Interactions:** `drag-drop`, `magnetic-hover`, `scroll-stack`, `scroll-progress`, `bottom-sheet`, `modal-vs-drawer`, `keyboard-shortcut`, `bulk-action`.

When a new tag is genuinely needed (not a synonym of an existing one), add it. Update this README's vocabulary list when you do.

---

## Citing references in reviews

When a saved reference is relevant to a review, cite it the same way you'd cite an NNg article:

```
[Major] Status pill design feels generic
**Where:** Customer table, "Status" column
**What's wrong:** Single-color filled pills with no leading icon — fails Carbon convention and Universal Design 4a (color alone shouldn't carry meaning).
**How to fix:** Reference design-references/components/2026-03-15-stripe-radar-status-pills.md — same Carbon-style pattern (leading dot + label) but with the brand's tinted-shadow treatment.
**Cites:**
- NNg, "Indicators, Validations, and Notifications" — https://www.nngroup.com/articles/indicators-validations-notifications/ [G]
- Carbon, Tag — https://carbondesignsystem.com/components/tag/usage
- design-references/components/2026-03-15-stripe-radar-status-pills.md
```

This compounds the library's value over time — referencing it in reviews makes future reviews faster.

---

## Pruning — keep the bar high

Once a year (or whenever the folder feels noisy), do a sweep:
1. Open each file.
2. If you wouldn't save it today, archive it (move to `design-references/.archive/`).
3. If a more recent reference replaces it, link the replacement at the top of the older file.

The library's value is its signal-to-noise ratio. Five excellent saves beat 50 mediocre ones.

---

## Self-review hooks (monthly)

The `scripts/self-review.py` script (see `../scripts/`) reads this folder once a month and checks:
- Are there references that have been added but never cited in a review? (Possibly low-value.)
- Are there tags with only one entry? (Possibly the tag is too narrow.)
- Are there URLs that 404'd at last check? (Stale.)
- Has the team added new references since last self-review?

Run it as part of the monthly nng-agent self-review workflow.

---

## Privacy and access

Some saved references will be from internal tools, beta products, or competitor surfaces under NDA. Treat references in `design-references/` as **private** by default — never quote or summarize them in outputs that go to third parties without checking. The skill's outputs (reviews, citations) can name the reference by filename, but should not paraphrase the content beyond what's in the markdown file's "Why this is saved" line.
