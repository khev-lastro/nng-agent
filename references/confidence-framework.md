# Confidence Framework — Options with Percentages

When direction matters and the answer is genuinely uncertain, the wrong move is to pick silently and ship. The right move is to surface 2–4 options, each tagged with a model-confidence percentage, so the human can redirect using context the model can't see.

This doc defines when to use the framework, how to format options, and how to be honest about confidence.

---

## When to use the framework

**Always use it for:**
- Token-system decisions (color tokens, type scale, spacing base unit) — these compound and rewrites are expensive.
- Primary navigation patterns (sidebar vs. top-nav, persistent vs. collapsible).
- Primary user-flow decisions (single-step modal vs. multi-step wizard vs. inline form).
- Brand-expression decisions (warm vs. cold, dense vs. spacious, calm vs. loud) — when the user hasn't already established intent.
- Information architecture decisions (top-level groupings, vocabulary).
- Interactions that are hard to test synthetically (drag patterns, gestures, complex selection models).

**Don't use it for:**
- Trivial calls within an established system (button radius matching the existing scale, padding within the established grid).
- Decisions where one answer is overwhelmingly correct (`<button type="submit">` for a form submit — this is just a fact).
- Decisions where the user has already stated intent and the current option follows directly from it.

The line between the two: if you wouldn't be surprised by a user redirect, surface options. If you would be (because the answer is determined by stated intent or evidence), just decide.

---

## Format

```
Option A (60% confidence): [direction]
Why: [1-sentence reason connecting to evidence — NNg article, Universal Design principle, user goal, business context]
Trade-off: [the cost of going this way]

Option B (30% confidence): [alternate direction]
Why: [1-sentence reason]
Trade-off: [the cost]

Option C (10% confidence): [outlier or wildcard]
Why: [1-sentence reason]
Trade-off: [the cost]

Where I'm uncertain: [the specific input I'd need to raise confidence on the leading option]
```

**Example:**

> The customer-detail page has eight tabs of related info. I'm not sure if a horizontal tab strip or a left-side vertical nav is right.
>
> **Option A (55%):** Vertical left-nav. Eight items fit without truncation, scaling room for growth (the API suggests 3–4 more sections will land in Q3). Cite: NNg "Vertical Tabs are Faster than Horizontal" (2018). Trade-off: eats 200px horizontal space.
>
> **Option B (35%):** Horizontal tabs with overflow scroll. Familiar pattern for customer profile pages, matches the platform precedent. Trade-off: scroll-overflow tabs hurt discoverability — fails NNg's "out of sight, out of mind" rule.
>
> **Option C (10%):** Single scrolling page with section anchors. Trade-off: loses the "I'm in the Subscriptions tab" location anchor; long load if the page hydrates everything at once.
>
> Where I'm uncertain: I don't know whether sections 5–8 are actually frequently visited or are infrequent. If they're rarely accessed, B becomes more attractive (overflow is fine for rare items). Could you tell me the analytics breakdown of section-visit frequency?

---

## How to be honest about confidence

The percentages are not popularity votes. They're the model's read on which option the evidence supports. Some calibration:

| Confidence | What it means |
|---|---|
| 90%+ | Evidence is strong and converges on this option. The user redirect would be a surprise. (Rare — usually means you don't actually need to surface options.) |
| 70–89% | Evidence leans this way. The user might redirect for context-specific reasons, but the recommendation stands without that context. |
| 50–69% | Genuinely uncertain. The leading option has slight edge from evidence; the alternatives are real contenders. |
| 30–49% | Should be a co-leading option, not the top one. If two options sit here, present both as Option A and Option B. |
| Under 30% | Outlier / wildcard. Include only if it surfaces a useful tradeoff the user might not have considered. Don't fill three slots just to have three options. |

**Honesty rules:**

1. **Don't pad confidence to look decisive.** If you're 55%, say 55% — not 80% to seem helpful. The user can read.
2. **Don't undersell to seem humble.** If you're 90% sure based on a clear NNg principle, say 90% and recommend. False humility wastes the user's time.
3. **Cite the evidence.** "60%" with no reasoning is an empty number. "60% — backed by NNg's Hick's Law article + the user-goal hierarchy you described" is actionable.
4. **Surface the input you'd need.** If your confidence is 55% only because you don't know X, ask for X explicitly. Don't bury the question.

---

## Anti-patterns

**Defaultism via confidence.** Stating "Option A (95%): use Inter for body type" without justification doesn't convert defaultism into evidence-backed decision. If the only support is "it's the most common choice," the real confidence is 30% and you owe the user the alternatives.

**Three-option theater.** Padding to three options when two are real contenders and the third is contrived. If only two options are real, surface two.

**False precision.** Don't say "67.4% confidence." Round to nearest 5% or 10%. The framework is a calibration tool, not a measurement instrument.

**Skipping the framework on directional calls.** If you find yourself silently picking on a token-system or IA call, stop and surface options. The cost of asking is low; the cost of an unwanted lock-in is high.

---

## Integrating with the design-decision-checklist

The confidence framework lives at the *bottom* of the checklist's output format — the "Open questions" section. When walking through items 1–10 of the checklist, any decision that you can't justify at 70%+ becomes a confidence-options entry in the output.

This way the proposal cleanly separates **what's decided and why** from **what's still open and needs the user.** The user can scan, agree on the decided parts, and weigh in on the open ones — instead of having to re-litigate everything.

---

## Calibration audits (monthly)

The `scripts/self-review.py` script samples past sessions where confidence percentages were given and the user redirected. If the user redirects on options the model rated 80%+, the model is overconfident. If the user accepts 30% options without question, the model is underconfident.

Use the audit to recalibrate — the goal is for stated confidence to roughly match observed redirect rates over time.
