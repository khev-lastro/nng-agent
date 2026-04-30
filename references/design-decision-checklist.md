# Design Decision Checklist

This is the framework for any design review or build under the nng-agent skill. Walk through it explicitly — surfacing the answers in chat, in the proposal doc, or in commit comments. Skipping a lens is how design becomes pretty-but-wrong.

The checklist is ordered: each item gates the next. If you can't answer item 3 (user goal), don't move to item 6 (development effort) — go back and ask.

---

## 1. Information Architecture

**Question:** what is the structure of this space, and *why* is it the right structure?

**Surface:**
- The top-level groupings (sidebar sections, navbar items, top-tab structure).
- The relationships between them (sibling, parent-child, cross-cutting).
- The vocabulary used to label each grouping.

**Test:**
- Read the IA aloud as a sentence. Does it make sense to someone outside the team? "Customers > Subscriptions > Plans" works. "Workspace > Modules > Hub" probably doesn't.
- Try a card sort with five plausible items the user might look for. Are they findable in under 3 clicks?

**Cite:** Rosenfeld & Morville's *Information Architecture for the Web*; NNg's "Information Architecture" topic articles.

---

## 2. Information Hierarchy

**Question:** what's first, what's last, and *why* does the visual order match cognitive priority?

**Surface:**
- The first thing the user's eye lands on (F-pattern entry — top-left, expectation).
- The visual weights: what's biggest, what's boldest, what's colored.
- The implicit "read this, then this, then this" path.

**Test:**
- The squint test (Dammyjay93 / interface-design skill): blur your eyes. Does the priority order survive blur? If a less-important element wins the blur test, the hierarchy is broken.
- The remove test: cover the top 1/3 of the screen. Can the user still understand what to do?

**Cite:** F-Pattern (NNg), Visual Hierarchy in UI Design (NNg), Hick's Law for primary action choice.

---

## 3. Main user goal

**Question:** what verb is the user here to do?

**Surface:**
- The single sentence: "The user opens this surface to ___."
- A list of secondary verbs that should be possible but not loud.

**Test:**
- If the answer is "use the dashboard" or "manage their account," you haven't found it. Push deeper. *Approve a pending invoice. Diagnose why a campaign underperformed. Schedule the next standup.*
- The verb test: the primary action button's label should match the verb. If the verb is "approve" and the button says "Submit," the IA or the verb is wrong.

**Cite:** Tasks-Not-Features (NNg), Jobs-to-be-Done framework.

---

## 4. Main pain points pre-solution

**Question:** what was painful or broken before this design existed?

**Surface:**
- The 1–3 most-cited user complaints from research, support tickets, sales calls, or stakeholder interviews.
- The current workaround the user is doing (spreadsheet, Slack message, manual export, calling a colleague).

**Test:**
- If you can't name the pain, you haven't talked to enough users — flag this to Khevin and ask. Don't proceed with confidence-95% recommendations on uncertain pain.
- The "would they uninstall a competitor for this?" test: if the new solution doesn't materially relieve the named pain, the design is decoration.

**Cite:** User Research First (NNg), Pain-Point Mapping articles.

---

## 5. Business context

**Question:** why are we building this *now*, what's the constraint, who's the stakeholder?

**Surface:**
- The deadline (real or self-imposed) and what's driving it.
- The team capacity (one designer-engineer or a squad of five).
- The strategic narrative: is this a "we have to ship to keep customer X" or "we're exploring a new market"?
- The blast radius if it goes wrong.

**Test:**
- If the design proposal would take 6 weeks and the team has 2 weeks, the proposal is wrong even if it's beautiful. Go back to scope.
- If the surface is internal and disposable, the bar is "useful enough." If it's customer-facing and load-bearing, the bar is much higher.

---

## 6. Development effort and human validation cost

**Question:** how many hours of build, review, QA, and stakeholder sign-off does this consume?

**Surface:**
- A rough effort score: S (under 1 day), M (1 week), L (1 month), XL (quarter).
- Who needs to validate before merge: design review, accessibility audit, legal, product, customer success.
- Whether automated tests can cover it or it needs human QA.

**Test:**
- An XL design with no clear customer outcome is almost always a defaultism trap dressed as ambition. Ask "what's the smallest thing that ships?" and propose that first.

---

## 7. Impact vs. effort

**Question:** for both AI-agent and human work — is this leverage or churn?

**Surface a 2x2:**
- High impact + low effort = ship it now.
- High impact + high effort = stage it; ship the smallest viable slice first.
- Low impact + low effort = ship if it's truly low-effort, otherwise skip.
- Low impact + high effort = don't ship. Document why we're not doing it.

**Test:**
- If you can't articulate the impact ("better UX") concretely, the impact is unmeasured and the effort risk is underweighted. Push for a measurable proxy: time-to-task, error rate, support-ticket volume, NPS, conversion.

---

## 8. Strategy fit

**Question:** how does this connect to the broader Lastro/Lais (or relevant org) roadmap?

**Surface:**
- The strategic theme this serves (e.g., "Lais Q3 onboarding revamp," "Lastro enterprise-readiness").
- Adjacent surfaces this design must coexist with — does the IA, type, color, density harmonize?
- The next 2–3 surfaces likely to be built — does this design choice constrain them in a useful way, or trap them?

**Test:**
- The "two-surfaces-from-now" test: imagine the next two surfaces that will be built after this. Will the patterns established here scale, or will they need to be rewritten?

---

## 9. Agent harmony

**Question:** does this contradict any other skill, agent, or convention already in the user's environment?

**How to check:**
1. Look in `~/.claude/skills/` for installed skills. Read their SKILL.md to see if they own a related concern (e.g., the existing `interface-design` skill owns visual craft; `lais-copywriter` owns Lais brand voice).
2. Look in `~/.claude/projects/<project>/memory/MEMORY.md` for accumulated user preferences and feedback.
3. If the recommendation contradicts an installed skill's directive, **defer to the installed skill** unless there's a documented reason to override. Surface the conflict to the user.

**Examples of contradiction to watch for:**
- Recommending a font that conflicts with `lais-copywriter`'s brand standards.
- Recommending a visual treatment that violates the `interface-design` skill's surface-elevation rules.
- Recommending an icon set other than Lucide (forbidden by user memory).
- Using emojis as UI (forbidden by user memory).

---

## 10. Objective justification per design decision

**Question:** for *every* placement, color, font, icon, size, position, and interaction — what's the reason?

**This is the hardest one and the one Khevin cares about most.** Run this filter on every visible decision in the proposal:

- **"It's clean" is not a reason.** Clean compared to what? Why is clean correct here?
- **"It's standard" is not a reason.** Standard for whom? Why is standard correct here?
- **"It works" is not a reason.** Works for what? Compared to what alternatives?

A valid reason connects the decision to:
- A user goal (item 3).
- A pain point (item 4).
- An NNg article, Universal Design principle, or empirical research finding.
- A stated intent (warm/cold, dense/spacious, calm/loud — interface-design skill).
- A constraint from business context (item 5).

If you can't justify a decision through one of those lenses, **don't make it yet.** Either gather more context, or surface the uncertainty to the user with a [confidence-framework](confidence-framework.md) options list.

---

## Output format when applying the checklist

When proposing a design, structure the response as:

```
## Context
1. IA: [structure + why]
2. Hierarchy: [order + why]
3. User goal: [verb]
4. Pain points: [1–3 named]
5. Business context: [deadline, capacity, strategic theme]
6. Effort: [S/M/L/XL + key validators]
7. Impact vs. effort: [2x2 placement + measurable proxy]
8. Strategy fit: [theme + 2-surfaces-from-now]
9. Agent harmony: [skills checked, conflicts resolved]

## Proposal
[Direction]

## Decisions and reasoning
- [Decision 1]: [reason — cited to NNg article / Universal Design principle / interface-design rule]
- [Decision 2]: [reason]
- [Decision N]: [reason]

## Open questions
- [Where confidence is below 70%, list options with %]
```

This output format is also used by the `review-template.md` for post-build reviews.
