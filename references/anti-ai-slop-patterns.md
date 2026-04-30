# Anti-AI-Slop Patterns — Project-Specific Lessons

Lessons captured from real reviews where the build looked like every other AI dashboard shipped since 2023. Reinforces and extends `anti-defaultism.md` with named patterns + named replacements.

---

## 1. The AI Assistant Card Cliché

### The pattern (banned)

Every AI feature shipped between 2023–2026 (Notion AI, Linear AI, Stripe Atlas suggestions, Slack AI, GitHub Copilot panels, Intercom Fin, Pipedrive AI insights, HubSpot Breeze) uses the same composition:

```
┌─[3px purple/violet left stroke]─────────────────────┐
│ ╔═══╗  SUGESTÃO DA IA                              │
│ ║ ✦ ║  Headline in semibold black                  │
│ ╚═══╝  Detail line in gray.                        │
│  (purple icon tile, sparkle/star/wand icon)        │
│                                          [Ver tudo →]│
└─────────────────────────────────────────────────────┘
```

The components, all of which are AI tells:

- **Colored left stroke** (3px, brand purple)
- **Colored icon tile** (square, brand-purple background, white sparkle/star/wand icon)
- **Uppercase eyebrow label** with letter-spacing 0.04–0.06em ("SUGESTÃO DA IA", "AI SUGGESTION", "INSIGHT")
- **Brand-colored CTA button** to the right
- **Sparkle/star/wand icon** as the AI metaphor

When a card has 4 of these 5 traits, it is the AI cliché regardless of the rest of the design.

### Why it fails

- It signals "AI feature" via decoration instead of trust through editorial framing.
- It looks identical to every competitor's AI feature, which destroys product personality.
- It positions the AI as a *feature*, not a *colleague*. For Lais specifically, the brand voice is "Lais is a colleague" (per `Lais.md` Copy Rules) — the cliché treatment frames her as a chatbot button.
- Users have learned to ignore these strips because they're nearly always selling something.

### The replacement: editorial framing

Drop the icon tile, drop the left stroke, drop the uppercase eyebrow. Use type hierarchy and journalism-style attribution:

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│  Lais notou: 7 leads qualificados sem retorno       │
│  há mais de 24h.                                     │
│                                                      │
│  A maioria entrou pelo WhatsApp direto. Vale uma    │
│  campanha de remarketing rápida para reaquecer       │
│  esses contatos.                                     │
│                                                      │
│  — análise de hoje, 09:42         [ Ver leads → ]   │
│                                                      │
└──────────────────────────────────────────────────────┘
```

Components:

- **No left stroke.** White card, same border treatment as every other card on the page.
- **No icon tile.** Lais's identity is carried by her name in the lede, not by a decoration.
- **Lede prefix** ("Lais notou:") functions like a newspaper byline. Sentence case, not title case.
- **Big readable headline** (font-display, 18–20px, weight 600). Quoting the actual finding, not framing it as a "feature".
- **Body paragraph** with reasoning (gray-800).
- **Attribution byline** at the bottom — em-dash + "análise de hoje, 09:42". This signals "human-style attribution" and dates the insight, addressing trust.
- **One primary CTA** with the actual verb the user would do, not "Ver tudo".

### Other acceptable AI-attribution patterns

- **Inline within page header.** `Imovy Corretora · Lais notou: 7 leads qualificados parados há +24h.` Insight becomes part of the page subtitle, no card at all.
- **Speech-bubble framing.** Small avatar (Lais's brand mark, not an icon tile) on the left, message-bubble shape, sentence-case copy. Frames Lais as a colleague.
- **Annotation directly on the chart.** When the insight is *about* a specific data point ("biggest drop is here"), annotate the chart instead of adding a separate card. Removes redirection.

### When you have multiple AI suggestions: use a stack

If the system can produce more than one suggestion at a time, **never** stack them as N consecutive banner cards down the page. That multiplies the AI-card cliché and turns the page into "AI noise."

Instead, use a single **suggestions queue** with a stack visual:

- One header: `Sugestões da Lais` + queue count chip (`X em fila`) + `Limpar tudo` action.
- One front card (full content + per-suggestion action) with the editorial framing above.
- 1–2 ghost cards peeking from behind (offset down 8px / 16px, slightly inset on the sides) — purely visual, not interactive.
- Pagination dots + "Próxima" + "X de Y" counter below.
- Empty state when all dismissed: `Tudo certo por aqui. A Lais avisa quando algo precisar de atenção.`

The pattern signals "there's more behind this" without rendering all of them at once. It also gives the user clear control: act on the front, dismiss it, or clear all. Encodes NNg heuristic 1 (visibility of system status, via the count) + heuristic 3 (user control, via dismiss/clear).

Tone encoding goes on the per-card label as a small dot + sentence-case word (`Atenção` / `Aviso` / `Crescimento` / `Plano`) — never as a full-card colored stroke.

For Lais specifically, the per-card lede stays attribution-style: `Lais notou:` / `Lais detectou:` / `Lais observou:` in `purple-800` — this is the brand voice, not decoration.

### Banlist (substring scan before shipping)

- `border-left: 3px solid` paired with any purple/blue/violet color → likely the cliché
- `text-transform: uppercase` paired with `letter-spacing: 0.0[3-6]em` and any AI-related word → likely the cliché
- A `<svg>` with sparkle/star/wand path (`<path d="m12 3-1.9 5.8`...) inside a colored tile → likely the cliché
- Class names like `.insight`, `.ai-card`, `.suggestion-card` paired with brand color → review for cliché

If three of those four greps hit, the card is the cliché.

---

## 2. Card Title Icons

### The pattern (defaultism)

Putting a Lucide topic icon to the left of every card title:

```
[chart icon] Leads por canal
[clock icon] Leads por horário em abril
[bar icon]   Leads semanais
[trend icon] Leads nos últimos 6 meses
```

This is the dashboard equivalent of the bouncing chevron — a decoration the model adds because every reference image had one.

### Why it fails

- The icons don't disambiguate. "Leads por canal" with or without an icon means the same thing.
- Inconsistent stroke widths and sizes tend to creep in across cards.
- They consume horizontal space that could carry data.
- Carbon's reference dashboard pattern (IBM's enterprise system, the canonical reference for dashboard UI per `carbon-cell-components.md`) does not put topic icons on card titles. It uses title text alone, with an optional `(i)` info tooltip.

### The rule

Drop topic icons from card titles. Keep:
- Title text (font-display, 16px, weight 600).
- Optional `(i)` tooltip glyph at 12px when there's a real explanatory tooltip — not for decoration.
- Optional action link on the right ("Ver detalhes →").

Exception: if two cards on the same page have nearly-identical titles ("Leads novos" vs "Leads ativos"), an icon may earn its place. That's rare.

---

## 3. Data Visualization Rules

See `data-viz-decision-tree.md` for the full decision tree. Top rules:

1. **No pie / donut charts.** Replace with horizontal ranked bars.
2. **Match chart type to data type.** Continuous time → line/area. Discrete buckets → bars. Don't use stacked area for monthly data.
3. **Stacked vs. grouped bars**: stacked when total matters more than parts ("how many leads per month?"); grouped when comparing parts directly ("sent vs. not-sent each month").
4. **Annotate insights directly on the chart**, not as a separate card. The annotation is the insight; the chart is the evidence.
5. **Y-axis baseline at zero** for bar charts (truncated baselines lie). For line charts showing change, truncated baseline is allowed *if labeled*.
6. **One color per series, not a rainbow.** For a 7-channel breakdown, use a sequential palette (purple-300 → purple-900) by rank, not 7 distinct hues.

---

## 4. The "Trigger on Redesign" Rule

When the user says any of these, automatically run the nng-agent workflow before generating:

- "redesign"
- "rework"
- "improve"
- "make this better"
- "refresh"
- "modernize"
- "fix this design"
- "update the look"
- "review and rebuild"

If you skip the workflow because the user "gave clear constraints," the build will silently default. The workflow is what catches defaults.

If unsure whether to invoke, prompt the user once: "Should I run the nng-agent design workflow before rebuilding (recommended)?" — but lean toward yes.

---

## 5. Self-Audit Before Shipping

Before claiming a build is done, run these greps on the file:

```bash
# AI assistant card cliché
grep -E "border-left:.*3px" file.html
grep -E "text-transform:.*uppercase.*letter-spacing.*0\.0[3-6]em" file.html
grep -E "Sugest[aã]o.*[A-Z][A-Z][A-Z]" file.html

# Pie / donut chart
grep -E "(donut|pie|conic-gradient)" file.html

# 3-equal-card row
grep -E "grid-template-columns:.*repeat\(3, 1fr\)" file.html

# Decorative card title icons
grep -B 1 "card-title.*svg" file.html | head -20

# Stacked area on monthly data
grep -E "(stacked.*area|trend.*area)" file.html
```

Each match deserves a justification or a fix. If you can't justify it in one sentence pointing to user goal or data semantics, it's a default.
