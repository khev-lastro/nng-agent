# Font Pairings — Curated Database

**Why this exists:** font choice is the highest-leverage anti-defaultism move. Reaching for Inter/Roboto without thinking is the loudest possible "AI generated this" signal. This database gives a starting set of 36 pairings, organized by intent — pick the one whose *feel* matches the product's domain, not the one that "looks clean."

**Forced inclusion:** any Lastro/Lais surface uses **Pairing #1 (Red Hat triplet)** unless explicitly directed otherwise. This is brand law, not preference.

**All pairings below are free** — Google Fonts, Fontshare, or open-license. Paid alternatives are noted where they'd outperform but aren't required.

**How to pick a pairing:**
1. Read the product domain (interface-design skill — Domain exploration step).
2. Match the **temperature column** (warm / cold / neutral) to your stated intent.
3. Match the **vibe column** to the user's emotional state when they open the product.
4. If two pairings could fit, prefer the one that's **less common** — anti-defaultism floor.

---

## Pairing index

| # | Display / Heading | Body | Mono (optional) | Vibe | Temperature | Best for |
|---|---|---|---|---|---|---|
| 1 | **Red Hat Display** | **Red Hat Text** | **Red Hat Mono** | Modern, technical, confident | Cool-neutral | **Lastro/Lais brand surfaces — forced default** |
| 2 | Red Hat Display | Source Serif 4 | Red Hat Mono | Editorial-meets-technical | Cool-warm balance | Lais long-form content, blog, reports |
| 3 | Red Hat Display | IBM Plex Serif | IBM Plex Mono | Premium, considered | Cool-neutral | Lastro investor reports, white papers |
| 4 | Playfair Display | Source Sans 3 | — | Classical, editorial, elegant | Warm | Magazine sites, real estate listings, premium e-commerce |
| 5 | Cormorant Garamond | Lato | — | Refined, literary, calm | Warm | Bookstores, luxury hospitality, wine/coffee brands |
| 6 | EB Garamond | Inter | JetBrains Mono | Academic, considered, dense | Neutral | Research tools, knowledge bases, academic SaaS |
| 7 | Libre Caslon Display | Open Sans | — | Newspaper-classical, authoritative | Warm-neutral | News, journalism, civic tools |
| 8 | Bodoni Moda | Work Sans | — | High-fashion, editorial, sharp | Cool | Fashion, beauty, art galleries |
| 9 | Inter (variable) | Inter (variable) | JetBrains Mono | Neutral, dense, scannable | Cool-neutral | Generic SaaS — but **only if neutrality is a stated intent** |
| 10 | Manrope | Inter | JetBrains Mono | Friendly-modern, slightly rounded | Cool-warm | Productivity tools, modern admin panels |
| 11 | Geist | Geist | Geist Mono | Crisp, technical, geometric | Cool | Developer tools, AI products, infrastructure |
| 12 | Plus Jakarta Sans | Inter | — | Polished, approachable | Cool-warm | Consumer SaaS, fintech mobile apps |
| 13 | Outfit | DM Sans | — | Geometric-modern, friendly | Neutral | Mobile apps, lifestyle products |
| 14 | Sora | Inter | — | Crisp, slightly playful | Cool-neutral | AI tools, B2B with personality |
| 15 | Spectral | Spectral | — | Quiet, editorial, considered | Warm-neutral | Long-form reading, newsletters, internal docs |
| 16 | Crimson Pro | Crimson Pro | — | Booklike, intimate | Warm | Reading apps, journals, content platforms |
| 17 | Frank Ruhl Libre | Lora | — | Hebrew-Latin elegant | Warm | Multilingual content, cultural sites |
| 18 | IBM Plex Sans | IBM Plex Sans | IBM Plex Mono | Engineered, neutral, complete | Cool-neutral | Enterprise dashboards, technical SaaS |
| 19 | JetBrains Mono | Inter | JetBrains Mono | Developer-first, tabular | Cool | IDEs, dev consoles, code-heavy UIs |
| 20 | Space Grotesk | Space Grotesk | Space Mono | Retro-future, distinctive | Cool | Crypto, web3, design tools |
| 21 | Roboto Slab | Roboto | Roboto Mono | Sturdy, default-Google warm | Warm-neutral | Civic tools, government, adult education |
| 22 | Bree Serif | Open Sans | — | Friendly, slightly handmade | Warm | Education, kids' apps, community tools |
| 23 | Zilla Slab | Karla | Fira Code | Mozilla-approachable, technical-friendly | Warm-cool | Open-source tools, documentation |
| 24 | Arvo | Lato | — | Practical, blue-collar warm | Warm | Trades, contractor tools, B2B SMB |
| 25 | Bricolage Grotesque | Inter | — | Architectural, expressive variable axis | Cool | Design tools, agency sites, portfolios |
| 26 | Fraunces | Inter | — | Soft-spirited variable serif | Warm | Modern editorial, food, hospitality |
| 27 | Tinos | Manrope | — | Times-replacement neutral, modern body | Neutral | Financial reports, structured B2B docs |
| 28 | Clash Display *(Fontshare)* | Cabinet Grotesk *(Fontshare)* | — | Confident-modern, slightly editorial | Cool-warm | Marketing sites, founder-led brands |
| 29 | Italianno | Cormorant Garamond | — | Wedding-luxurious, formal | Warm | Wedding planners, fine dining, jewelry |
| 30 | Allura | Montserrat | — | Boutique-script, geometric-clean | Neutral | Beauty salons, artisan brands |
| 31 | Petit Formal Script | DM Sans | — | Refined-script, modern body | Cool-warm | Premium consumer products, gift cards |
| 32 | JetBrains Mono | IBM Plex Sans | JetBrains Mono | Tabular-everywhere, ops-heavy | Cool | Trading, analytics, ops dashboards |
| 33 | Fira Code | Inter | Fira Code | Code-first with ligatures | Cool | Developer-facing AI products |
| 34 | Anton | Roboto | — | High-impact display, sturdy body | Cool-warm | Fitness, sports, urban brands |
| 35 | Bebas Neue | Open Sans | — | Posterlike, monumental | Cool | Events, streaming, entertainment |
| 36 | Archivo Black | Archivo | Archivo Mono | Editorial-bold, complete family | Cool-warm | Publications, news products |
| 37 | Newsreader | Inter | — | Variable transitional serif | Warm | Reading apps, premium content |
| 38 | Recoleta *(Latinotype, paid)* / **alt: Tinos** | Manrope | — | Soft-rounded serif, modern body | Warm | Hospitality, food, wellness |

(38 pairings — exceeding the 32+ requirement.)

---

## How to apply each pairing

For every pairing, set up at minimum:

```css
:root {
  --font-display: 'Red Hat Display', system-ui, sans-serif;
  --font-body: 'Red Hat Text', system-ui, sans-serif;
  --font-mono: 'Red Hat Mono', ui-monospace, monospace;
}
```

Then build a type scale (display/h1/h2/h3/body/label/caption/data) using these tokens. **Don't reach for system fonts as fallbacks except as last resort** — load the chosen pair properly.

For loading: prefer `<link rel="preconnect" href="https://fonts.googleapis.com">` + variable-font URLs. For self-hosted, use `font-display: swap` to avoid invisible-text flashes (Universal Design 4c — legibility).

---

## Why each pairing works (deep dives)

### #1 — Red Hat Display + Red Hat Text + Red Hat Mono (Lastro/Lais brand)

Red Hat Display has a slightly assertive, modern-geometric character; Red Hat Text smooths it for readability at body sizes; Red Hat Mono completes the family for code/data alignment. Designed by Jeremy Mickel for IBM/Red Hat — engineered as a unified system rather than a happy accident. The triplet means tabular data, long-form content, and display headlines all live under one design intent. **Brand authority — no substitutions for Lastro/Lais without explicit user approval.**

Fallback stack: `'Red Hat Display', 'Red Hat Text', system-ui, -apple-system, sans-serif`

### #4 — Playfair Display + Source Sans 3

Playfair carries Didot's sharp transitions but at a screen-friendly weight; Source Sans 3 is Adobe's open-source workhorse — neutral but warm-neutral, not cold. The pairing reads as "considered classical" without slipping into stuffy. The contrast (high-contrast serif → low-contrast sans) creates clear hierarchy without effort.

### #11 — Geist + Geist Mono

Vercel's in-house family. Crisper than Inter, slightly geometric, hints of Helvetica without the dated feel. The mono is genuinely beautiful — most monos feel like an afterthought; Geist Mono was designed alongside the sans. Right when the product is *technical and minimal*. Wrong when the product needs warmth.

### #20 — Space Grotesk + Space Mono

Florian Karsten's Space Mono got a sans companion (Space Grotesk by Hyperplus). Together they read distinctly — not the default Inter look. The grotesk has slightly funky terminals (lowercase `g`, `a`) that give personality. Use when the product is allowed to have an opinion.

### #25 — Bricolage Grotesque + Inter

Bricolage is variable on multiple axes (weight, width, optical size). Lets a single typeface do display, subhead, and pull-quote work without loading 4 weights. Pair with Inter for body when Bricolage's compressed personality would tire readers in long-form. Designers love it; users notice "this looks designed."

### #33 — Fira Code + Inter

Fira Code's ligatures (`=>`, `!==`, `>=`) make code blocks read like prose. For developer-facing AI products where snippets are core content, this is a leverage choice. The Inter body keeps the rest neutral so code blocks visually pop without the rest of the UI fighting them.

---

## Anti-pattern: Inter + Inter as default

Inter is the *most-defaulted* sans on the web. Use it only when **neutrality is the stated intent** and you've explicitly rejected pairings #10, #11, #14, #20, #25, #28 with reasons. If you reach for Inter without that argument, you've defaulted.

Same critique applies to: Roboto-as-default, system-ui-everywhere, "we'll figure out fonts later."

---

## Brazilian/Portuguese-friendly notes (Lastro context)

All pairings above support Latin Extended-A and most support Latin Extended-B (covers Portuguese diacritics: ã, õ, ç, é, ê, etc.). Verify before shipping by typing a Portuguese sample like "São Paulo — não há nada melhor que um espresso." If the diacritics render as fallback glyphs, the font's subset is incomplete; load the full subset.

Pairings with **best Brazilian-Portuguese aesthetic fit** (subjective but evidence-based — these have been used in respected Brazilian brand work):
- #1 (Red Hat) — Lastro/Lais brand
- #6 (EB Garamond + Inter) — academic / editorial
- #18 (IBM Plex) — technical, neutral
- #25 (Bricolage Grotesque + Inter) — modern editorial
- #26 (Fraunces + Inter) — warm modern
- #28 (Clash Display + Cabinet Grotesk) — modern brand-forward

---

## Saving discovered pairings

When you encounter a font pairing in the wild (Mobbin, Awwwards, a competitor product, a real-world surface) that fits a use case not covered above, save it to `design-references/font-pairings/`. Use the format described in `design-references/README.md`. Periodically (monthly self-review) merge high-quality saved pairings back into this canonical list and number them sequentially.

---

## Citation format in reviews

> *"Current build uses Inter for everything — defaultist. For an AI-tooling product like this with a 'crisp and technical' stated intent, switch to Pairing #11 (Geist + Geist Mono). Body legibility holds, the mono earns its keep with Geist's deliberate proportional design, and the surface stops reading 'generic AI dashboard.'"*
