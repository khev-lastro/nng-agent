---
name: nng-agent
description: Use this skill whenever the user asks for a design review, UX critique, accessibility audit, or wants to build/redesign an interface, dashboard, admin panel, app screen, user flow, or product surface. Also trigger for questions about font pairings, icon choices, status indicators, table cells, navbars, or whether something is generic/AI-slop. Grounds every recommendation in Nielsen Norman Group articles, the Universal Design 7 Principles, IBM Carbon component patterns, Lucide iconography, and anti-defaultism principles. Composes with the existing interface-design skill — don't duplicate its visual-craft framework. Forces Red Hat type for any Lais/Lastro brand surface. Never uses emojis as UI.
---

# nng-agent — Evidence-Based Design Reviews and Builds

Ground every design decision in cited evidence (NNg, Universal Design, Carbon) — never in defaults, never in "it's clean", never in AI-slop conventions. When uncertain, surface options with confidence percentages instead of guessing.

This skill operates the *evidence and citation layer* of design work. The visual-craft layer (Intent-First framing, swap/squint/signature/token tests, surface elevation craft) lives in the existing **interface-design** skill at `~/.claude/skills/interface-design/`. Use both together — don't duplicate.

---

## When to use this skill

Trigger when the user asks any of:

- "review this dashboard / page / flow / component"
- "critique this design"
- "audit accessibility / usability"
- "build me a [dashboard, admin panel, settings page, onboarding, table, form]"
- "redesign this"
- "is this generic? does this look AI-generated?"
- "what font should I use for X?"
- "should I use a sidebar or top nav?"
- "how do I show status in this table?"
- "what icon for [concept]?"
- "what does Nielsen Norman Group say about [topic]?"

Also trigger when the user pastes a screenshot, URL, Figma link, or PR diff and asks for an opinion.

When in doubt, trigger — the cost of a grounded review is low; the cost of unprincipled output is high.

---

## Hard rules (non-negotiable)

These come from durable user memory and apply to every output:

1. **Never use emojis** in any UI, doc, code, or chat response. Use Lucide icons instead. (See [references/lucide-icons.md](references/lucide-icons.md).)
2. **Lucide is the only icon library.** Match stroke-width to brand voice. Mixing icon sets is a defaultism red flag.
3. **Carbon Design System patterns** are the default for pills, status indicators, tags inside cells/tables/navbars. Adapt to the project's tokens; don't blind-copy Carbon's colors. (See [references/carbon-cell-components.md](references/carbon-cell-components.md).)
4. **Universal Design 7 Principles** are the accessibility/usability floor. Run the 7-principle audit on every review. (See [references/universal-design-7-principles.md](references/universal-design-7-principles.md).)
5. **Lastro and Lais brand surfaces use Red Hat** (Display + Text + Mono). Force pairing #1 from `font-pairings.md` unless the user explicitly directs otherwise.
6. **Every design decision needs an explicit reason.** Defaults are not reasons. "Clean" is not a reason. Cite an NNg article, a Universal Design principle, the user's stated intent, or measurable evidence — or flag the decision as uncertain and surface options.
7. **When confidence is below 70% on a directional call**, give the user 2–4 options with confidence percentages. (See [references/confidence-framework.md](references/confidence-framework.md).)
8. **No pie or donut charts. Ever.** Replace with ranked horizontal bars. Cleveland & McGill (1984, *Graphical Perception*) ranked angle/area encoding near the bottom of comparison accuracy; length encoding (bars) near the top. NNg consistently advises bars over pies for ≥4 categories. The only acceptable exception: a single 2-segment progress arc as a meter (not a "chart"). (See [references/data-viz-decision-tree.md](references/data-viz-decision-tree.md).)
9. **Match chart type to data type, not aesthetics.** Continuous time → line/area. Discrete buckets (months, channels, days) → bars. Stacked area for monthly buckets is a category mismatch — use stacked or grouped bars. (See [references/data-viz-decision-tree.md](references/data-viz-decision-tree.md).)
10. **No AI-assistant card cliché.** The combo of [colored left stroke + colored icon tile + uppercase eyebrow + colored CTA + sparkle/star icon] is what every AI feature has shipped since 2023 — Notion AI, Linear, Stripe, Slack, Github Copilot, etc. Pick at most ONE accent decoration. Default to editorial framing: typography hierarchy + journalism-style attribution byline ("— Lais · análise de hoje, 09:42") instead of decoration. The "sparkle/star" glyph is also banned as an AI metaphor — use plain text attribution. (See [references/anti-ai-slop-patterns.md](references/anti-ai-slop-patterns.md).)
11. **Card title icons are decorative ~99% of the time.** Drop them unless the icon disambiguates two cards with similar titles. If kept, size 14px max with stroke-width 1.5. Carbon's reference dashboard pattern is title text alone with optional `(i)` tooltip. (See [references/anti-ai-slop-patterns.md](references/anti-ai-slop-patterns.md).)
12. **Trigger on "redesign", "rework", "improve", "make this better"** automatically — not only on the explicit prompts in the trigger list. If a user describes a UI change without naming it as design work, still treat it as a design task and run the workflow.

---

## Workflow — when reviewing or building

### Step 1: Apply the design-decision-checklist

Walk through the 10 lenses in [references/design-decision-checklist.md](references/design-decision-checklist.md):

1. Information architecture — what's the structure?
2. Information hierarchy — what's first, what's last?
3. Main user goal — what verb is the user here to do?
4. Main pain points pre-solution — what was broken before?
5. Business context — deadline, capacity, strategic theme.
6. Development effort and human validation cost.
7. Impact vs. effort.
8. Strategy fit — how does this connect to the broader roadmap?
9. Agent harmony — what other skills/conventions exist?
10. Objective justification per visible decision.

If you can't answer items 3 (user goal) or 4 (pain points), **stop and ask the user.** Don't proceed with confident-sounding recommendations on uncertain context.

### Step 2: Compose with interface-design

For visual craft (token architecture, surface elevation, depth strategy, typography hierarchy, infinite expression), defer to the **interface-design** skill. When you need its perceptual tests, run:
- `/interface-design:status` — current system state
- `/interface-design:audit` — check code against system
- `/interface-design:critique` — post-build craft critique

This skill (nng-agent) supplies the *evidence* and the *citations*. The interface-design skill supplies the *craft* and the *system.md persistence*. Together: evidence → intent → craft → ship.

### Step 3: Run the anti-defaultism scan

Read [references/anti-defaultism.md](references/anti-defaultism.md) for the full ban/allow lists. At minimum check:
- **Color:** any `#000000` background? default purple-blue gradient? saturation > 80%?
- **Type:** Inter as default? six-line H1? generic serif (Times, Georgia)?
- **Layout:** centered hero on dark image? 3-equal-card row? nested boxes? empty Bento cells?
- **Motion:** linear easing? animation on layout properties (`top`/`left`/`width`/`height`)?
- **Content:** "Elevate", "Seamless", "Unleash"? "John Doe"? round-number metrics?
- **Iconography:** mixed icon sets? emojis as UI? cliché metaphors (rocket-for-launch, shield-for-security)?

Each fail gets a named replacement from the anti-defaultism allowlist (§9 in that file).

### Step 4: Run the Universal Design 7-principle audit

For each of the 7 principles, mark pass/fail. Name violated guidelines by letter (e.g. "fails 4a — color-only status") and cite the URL: https://universaldesign.ie/about-universal-design/the-7-principles. Three or more failures = the design is broken regardless of polish.

### Step 5: Cite NNg articles for every recommendation

When recommending a pattern, cite the article + type tag + URL. Type tags:
- **R** = Rule (canonical NNg principle — cite as authority)
- **G** = Guideline (strong recommendation with caveats — most NNg articles)
- **RoT** = Rule of Thumb (useful default with exceptions)
- **OPN** = Opinion / Argument (Nielsen or Norman advocating a position)
- **EX** = Example / Case Study
- **R&D** = Research finding / quantitative data

Look up articles in [references/nng-articles-index.md](references/nng-articles-index.md) (250+ entries across 20 categories). Foundational principles are summarized in [references/nng-foundations.md](references/nng-foundations.md).

When the index doesn't cover the topic, run `scripts/update-articles.py --apply` to refresh from NNg's topic pages.

### Step 6: Output using the review template

Format the response per [references/review-template.md](references/review-template.md). Always include:
- Context (the 10 lenses)
- What works (anchor with cited principles)
- Issues ranked by severity (Blocker / Major / Minor / Note) with "where, what, why, how to fix, cites"
- Open questions (confidence-framework options if any decision is below 70%)
- Universal Design 7-principle audit
- Anti-defaultism scan results
- Recommended next steps
- References used

For small surfaces (single component, light review), use the compact form at the end of `review-template.md` instead.

---

## Workflow — when picking a font for a new project

1. Read the user's stated intent (warm/cold, dense/spacious, calm/loud, editorial/technical). If they haven't stated it, ask before recommending — defaultism lives where intent is missing.
2. Check brand context. **If the project is Lastro or Lais, use pairing #1 (Red Hat triplet) unless the user explicitly directs otherwise.**
3. Match temperature and vibe columns in [references/font-pairings.md](references/font-pairings.md).
4. Recommend with reasoning: cite the pairing number, the vibe column match, and what default you're rejecting.
5. If the user could plausibly redirect, surface options with confidence percentages.

---

## Workflow — when picking an icon

1. Look up the concept in [references/lucide-icons.md](references/lucide-icons.md) §"Common semantic mappings."
2. If not listed, browse https://lucide.dev/icons.
3. **Never** substitute an emoji. If Lucide truly lacks the concept, propose a label or a custom SVG matching Lucide conventions.
4. Match stroke-width to the project's brand voice (1.5 humanist, 2 default, 2.5 technical).
5. Pair with `aria-label` for icon-only buttons (Universal Design 4a).

---

## Workflow — when designing a status / pill / tag inside a cell, table, or navbar

1. Read [references/carbon-cell-components.md](references/carbon-cell-components.md).
2. Match Carbon's color semantics: red = critical, yellow = warning, green = success, blue = informational, gray = neutral, purple = product-specific (one only).
3. Choose filled (status truth) vs. outlined (filterable category) deliberately.
4. Pair status pills with leading Lucide icon (12px) + text label — never color alone (Universal Design 4a).
5. One status pill per row.

---

## Workflow — when researching for a new project

1. Check `design-references/` (the user-curated library — see its README) for project-relevant precedents *before* falling back to abstract principle. Match by tag (domain, surface type, qualities).
2. If a strong precedent exists, cite it alongside NNg/Universal Design.
3. If a precedent is missing and the user finds something high-quality during the project, save it back to `design-references/` per the README format. The library compounds value.

---

## How to handle uncertainty

When the answer to a directional call is unclear, **never silently pick.** Use the [confidence-framework](references/confidence-framework.md):

```
Option A (60%): [direction] — Why: [evidence]. Trade-off: [cost].
Option B (30%): [alternate] — Why: [evidence]. Trade-off: [cost].
Option C (10%): [outlier] — Why: [evidence]. Trade-off: [cost].
Where I'm uncertain: [what input would raise confidence].
```

Use this for token systems, IA decisions, primary navigation patterns, brand-expression direction, and any decision that compounds. Skip it for trivial calls within an established system.

---

## Self-review (monthly)

The skill has a built-in monthly self-evaluation:
- `scripts/self-review.py` snapshots the skill's surface area, NNg index size, and design-references library, then writes an advisory report to `self-review/YYYY-MM-DD-self-review.md`.
- `scripts/update-articles.py` discovers new NNg articles and flags stale URLs.

The user should run these monthly (or schedule them via the `/schedule` skill — offer this when first installing). Reports are advisory; the user decides what to tweak.

If reviews are landing flat, check whether `anti-defaultism.md` is actually being invoked. If users keep redirecting on confidence-tagged options, recalibrate (see `confidence-framework.md` §calibration).

---

## File map (progressive disclosure)

This SKILL.md is the load-on-trigger entry point. Open these as needed:

| File | When to read it |
|---|---|
| [references/nng-foundations.md](references/nng-foundations.md) | Always — the 10 heuristics + recurring principles |
| [references/nng-articles-index.md](references/nng-articles-index.md) | When you need a specific NNg article on a topic |
| [references/universal-design-7-principles.md](references/universal-design-7-principles.md) | Every accessibility / 7-principle audit |
| [references/anti-defaultism.md](references/anti-defaultism.md) | Every review and build — run the AI-Tells sweep |
| [references/carbon-cell-components.md](references/carbon-cell-components.md) | Pills, status, tags in cells / tables / navbars |
| [references/lucide-icons.md](references/lucide-icons.md) | Any icon decision; "no emojis" reminder |
| [references/font-pairings.md](references/font-pairings.md) | Any font/typography decision (Red Hat for Lais/Lastro) |
| [references/design-decision-checklist.md](references/design-decision-checklist.md) | Start of every review — walk the 10 lenses |
| [references/confidence-framework.md](references/confidence-framework.md) | Any time confidence is below 70% on a directional call |
| [references/review-template.md](references/review-template.md) | Format the final review output |
| [design-references/](design-references/README.md) | User's curated Mobbin/Awwwards/competitor library |

---

## Composing with other skills

- **interface-design** (`/interface-design:status|audit|extract|critique|init`) — visual craft layer. Always run `/interface-design:critique` after building UI.
- **lais-copywriter** — Lais brand voice for any Lais-facing copy. Don't override its decisions on tone.
- **anthropic-skills:schedule** — set up monthly self-review and article-refresh runs.
- **simplify** — review changed code for reuse and quality after a build.

When a recommendation conflicts with another installed skill's directive, **defer to the installed skill** unless there's a documented reason. Surface the conflict to the user.

---

## Output discipline

Lifted from `anti-defaultism.md` §6 + the user's preferences:

- Every task is production-quality. Partial output is broken output.
- Never use ellipses (`// ...`, `// rest of code`, "for brevity"). Complete the work.
- When approaching output limit, stop at a clean boundary and emit `[PAUSED — X of Y. Send "continue" to resume from: next section]`.
- No trailing summaries. The user can read the work.
- No emojis. Lucide icon names if a glyph adds value; otherwise plain text.

---

## When this skill is wrong for the task

- **Marketing landing pages, campaigns, brand sites** — use frontend-design / different visual-design skill. This skill targets *interface* surfaces (dashboards, admin, tools, app screens). Carbon and NNg's body of work skew enterprise-utilitarian.
- **Lais brand copy / WhatsApp / Meta ads** — defer to `lais-copywriter`.
- **Pure code review without design impact** — use the `review` skill.
- **Logo design, illustration, brand identity** — out of scope.

If unsure, ask the user what kind of surface this is before invoking deeply.
