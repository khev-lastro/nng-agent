# Review Template

This is the canonical output structure for any design review the nng-agent skill produces. Whether reviewing a screenshot, a Figma frame, a deployed URL, a PR diff, or a verbal description, the structure stays the same. Fill in only the sections that have content — never pad to look thorough.

The structure is ordered to match how a stakeholder reads: context → severity-ranked findings → confident options → next-step ask. They can stop after the first issue and still know what to do.

---

## Template

```markdown
# Design Review — [surface name / PR title / Figma frame name]

**Reviewed:** [YYYY-MM-DD]
**Reviewer:** Claude (nng-agent skill)
**Source:** [URL / Figma link / file paths / screenshot path]

---

## 1. Context (from the design-decision-checklist)

- **Information architecture:** [structure + why]
- **Hierarchy:** [order + why]
- **User goal:** [verb the user is here to do]
- **Pain points addressed:** [1–3 named]
- **Business context:** [deadline, capacity, strategic theme — if known]
- **Effort:** [S/M/L/XL]
- **Strategy fit:** [how this connects to the broader roadmap]
- **Agent harmony:** [related skills checked: interface-design, lais-copywriter, etc.]

If any field is unknown, write "Not provided — [implication for review confidence]" instead of guessing.

---

## 2. What works (anchor the review)

Lead with 1–3 specific things that are right. Reference the principle they satisfy.

- [Element] — [why it works] — Cite: [NNg article / Universal Design principle / Carbon convention]
- [Element] — [why it works] — Cite: [...]

Keep this short. The point is not to be nice; it is to ground the rest of the review in shared standards so the user knows the bar is principled, not arbitrary.

---

## 3. Issues, ranked by severity

Use four severity tiers:

- **Blocker** — fails an accessibility standard, breaks a user-critical flow, or violates a hard NNg Rule (R). Must fix before ship.
- **Major** — significantly hurts usability or clarity for a meaningful user segment. Should fix before ship.
- **Minor** — cosmetic, edge case, or improvement that compounds over time. Fix when convenient.
- **Note** — observation that may matter as the surface evolves; not actionable now.

Format each issue:

```
### [Severity] [Issue title — what's wrong, in one phrase]

**Where:** [specific element / line / component]
**What's wrong:** [one paragraph, plain language]
**Why it matters:** [the principle being violated, in plain language]
**How to fix:** [the smallest change that resolves it]
**Cites:**
- NNg, "[Article title]" — [URL] [R/G/RoT/OPN/EX/R&D]
- Universal Design [Principle N, guideline Na] — https://universaldesign.ie/about-universal-design/the-7-principles
- [Optional: Carbon, Lucide, interface-design skill rule]
```

For visual/craft issues, also add a citation to the existing interface-design skill or to taste-skill's anti-defaultism file when relevant — these own the visual-craft layer.

---

## 4. Open questions (where confidence is below 70%)

If any decision recommendation is below 70% confidence, surface it here in the [confidence-framework](confidence-framework.md) format:

```
### [Decision area]

**Option A (X% confidence):** [direction]
Why: [one-line, evidence-cited]
Trade-off: [one-line]

**Option B (Y%):** [alt direction]
Why: ...
Trade-off: ...

**[Optional Option C (Z%)]**

Where I'm uncertain: [specific input I'd need to raise confidence]
```

Don't pad this section if the decisions were genuinely unambiguous. Empty is fine.

---

## 5. Universal Design 7 Principles — pass/fail audit

A quick checkmark per principle, with a one-line note where there's a fail:

| # | Principle | Pass | Notes |
|---|---|---|---|
| 1 | Equitable Use | ✓ / ✗ | [if fail, name the violation by guideline letter, e.g. 1b] |
| 2 | Flexibility in Use | | |
| 3 | Simple and Intuitive Use | | |
| 4 | Perceptible Information | | |
| 5 | Tolerance for Error | | |
| 6 | Low Physical Effort | | |
| 7 | Size and Space for Approach and Use | | |

(Use ✓ / ✗ — never emojis. Lucide icons are fine if rendering allows; plain text is fine if not.)

---

## 6. Anti-defaultism scan

Run the AI-Tells sweep from `anti-defaultism.md`:

- **Color:** [pass / specific tells found, e.g. `#000000` background, default purple-blue gradient]
- **Type:** [pass / Inter as default, Times-style serif, six-line H1, etc.]
- **Layout:** [pass / centered hero with H1 on dark image, 3-equal-card row, nested boxes, empty Bento cells]
- **Motion:** [pass / linear easing, animation on layout properties, no IntersectionObserver]
- **Content:** [pass / "Elevate", "Seamless", "John Doe", round-number metrics]
- **Iconography:** [pass / mixed icon sets, emoji as UI, stroke-width inconsistency]

For each fail, name the specific replacement (drawn from `anti-defaultism.md` §9 allowlist).

---

## 7. Recommended next steps

A short ordered list for the user:

1. [Highest-leverage fix — which issue, which file/element]
2. [Next]
3. [Next]
4. (If applicable) Validate with a 5-user usability test on [specific flow].
5. (If applicable) Run /interface-design:critique on the implementation after fixes.

If the user should run another skill (`/interface-design:audit`, `/lais-copywriter`, `/critique`), recommend that explicitly.

---

## 8. References used in this review

A bulleted list of every NNg article, Universal Design principle, Carbon page, or other source linked above, deduplicated. This is for the user to follow up.

```

---

## Style rules for the review

1. **Always cite the type tag** (R / G / RoT / OPN / EX / R&D) when citing an NNg article. The tag tells the user how strong the claim is.
2. **One actionable issue per "Issue" block.** Don't bundle three problems into one bullet — they're hard to triage that way.
3. **Concrete, not abstract.** "The button is too small" is abstract. "The 'Delete' button has a 24×24 hit target on mobile, below the WCAG 2.5.5 minimum of 44×44 (Universal Design 7c)" is concrete.
4. **Reference design-references/ when you cite Mobbin/Awwwards material.** If the user has saved a relevant Mobbin example to `design-references/`, link it as a positive reference.
5. **No emojis.** Use Lucide icon names if a glyph adds value; otherwise plain text.
6. **Brevity beats thoroughness if the thoroughness is repeating principles.** State principles once; cite them by URL.
7. **End with a clear ask.** "Want me to do X next?" beats trailing into uncertainty.

---

## Light-mode review (when full template is overkill)

For small surfaces (a single component, a single PR diff, a single tooltip copy revision), the full template is heavy. Use this compact form instead:

```markdown
**Quick review — [target]**

**Verdict:** [Ship / Fix first / Rework]

**Top issue:** [one issue, with citation]
**Quick win:** [if there's an easy improvement]
**Open question:** [if something is unclear, with confidence-framework options]
```

Reach for the full template when:
- The surface is a primary user flow (onboarding, checkout, dashboard primary path).
- The user asked for a "review" or "critique."
- More than one issue tier exists.
- The decision will compound (token system, navigation pattern, IA call).

Reach for the light form when:
- The surface is a small, isolated component.
- The user asked a yes/no question.
- The change is reversible at low cost.
