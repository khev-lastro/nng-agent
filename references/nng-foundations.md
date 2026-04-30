# NNg Foundations — The Principles That Cite Most

This is the synthesis layer above `nng-articles-index.md`. The articles index is comprehensive but flat; this file pulls the recurring principles that get cited in *most* reviews into one place, so they can be loaded once instead of re-fetched per session.

When a review needs depth on a specific topic, jump from this file to the matching category in `nng-articles-index.md`. When the user asks "where did this rule come from?", cite the article URL from the index, not this file.

---

## The 10 Usability Heuristics (Nielsen, 1994 — refined ongoing)

These are the most-cited principles in NNg's body of work. Anything you review should pass all ten. Failures get listed by number.

| # | Heuristic | What it means in interface review |
|---|---|---|
| 1 | **Visibility of system status** | The user always knows what's happening — loading, saving, processing, queued, errored. Silent UI is broken UI. |
| 2 | **Match between system and the real world** | Vocabulary, metaphors, and conventions match the user's domain — not the developer's. |
| 3 | **User control and freedom** | Undo, redo, exits, cancellable destructive actions, "back" that actually goes back. |
| 4 | **Consistency and standards** | Same word means the same thing across the product; same component looks the same on every surface; platform conventions are honored unless there's a strong reason. |
| 5 | **Error prevention** | Confirmations on destructive, type-to-confirm on irreversible, format validation that catches before submit. |
| 6 | **Recognition rather than recall** | The user doesn't have to remember what they saw on a previous screen. Show options, don't make users type from memory. |
| 7 | **Flexibility and efficiency of use** | Power users get accelerators (keyboard shortcuts, command palette, bulk actions); novices aren't burdened by them. |
| 8 | **Aesthetic and minimalist design** | Every visual element competes with every other for attention. Decoration with no informational role is noise. |
| 9 | **Help users recognize, diagnose, and recover from errors** | Error messages name what happened, why, and what the user can do. "Something went wrong" is broken. |
| 10 | **Help and documentation** | Searchable, contextual, task-focused, with concrete steps. In-context tooltips beat separate help pages. |

**Citation:** [10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/) (NNg).

---

## The "rules vs. guidelines vs. rules-of-thumb vs. opinion" tagging

NNg publishes content at different strength levels. Knowing which is which prevents over- and under-citing.

- **Rule (R):** A position the article frames as essentially-non-negotiable. Examples: 10 Heuristics; Response Time Limits (0.1s/1s/10s); Trustworthiness 4 Factors; Mental Models. Cite as authority.
- **Guideline (G):** Strong recommendation backed by NNg's research, with caveats for context. Most NNg articles fall here. Cite as best-practice with the project's context as moderator.
- **Rule of Thumb (RoT):** Useful default that fails in specific contexts. Apply unless there's a documented reason not to.
- **Opinion / Argument (OPN):** Norman or Nielsen advocating a position — sometimes against an industry trend (e.g., the Mobile-First critique, the Liquid Glass critique). Cite as expert opinion, not as proven research.
- **Example / Case Study (EX):** Demonstrative, not prescriptive.
- **Research finding / quantitative data (R&D):** Empirical results from NNg's eyetracking, usability tests, surveys. Often forms the backbone of a Guideline or Rule but isn't itself a directive.

**Why this matters:** quoting an Opinion as if it were a Rule loses credibility with the user. If you cite the Mobile-First critique, name it as Nielsen's argument, not "NNg's rule." When uncertain, default to **G** with a "?" suffix.

---

## Recurring foundational principles (cite these in most reviews)

### Information scent (Pirolli & Card, NNg-popularized)

Users follow links and labels that look like they'll lead to what they want. Vague labels (e.g., "Solutions", "Resources") have low scent and cause exhaustive browsing or abandonment. Specific labels ("Tax forms for freelancers") have high scent.

Article: [3 Common IA Mistakes (All Due to Low Information Scent)](https://www.nngroup.com/articles/3-ia-mistakes/).

### Recognition vs. recall (heuristic 6, expanded)

Recognition (seeing a familiar option) is far easier than recall (typing or remembering). When designing, prefer visible options to memory-based input — but balance against aesthetic minimalism.

Article: [Memory Recognition and Recall in User Interfaces](https://www.nngroup.com/articles/recognition-and-recall/).

### Progressive disclosure

Defer rare or advanced options to a secondary screen, "More options" toggle, or settings deep-dive. Reduces cognitive load on the primary path. The risk: hiding too aggressively makes important options unfindable.

Article: [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/).

### Fitts's Law

Time to acquire a target = `a + b * log2(D/W + 1)`. In plain terms: bigger and closer = faster. Critical CTAs must be large, near the user's gaze, and not adjacent to dangerous targets.

Article: [Fitts's Law and Its Applications in UX](https://www.nngroup.com/articles/fitts-law/).

### Hick's Law

Time to make a choice = `a + b * log2(N+1)`. More options = slower decision. The cure is grouping, hierarchy, and progressive disclosure — not removing options the user actually needs.

(Hick's Law is referenced in many NNg articles but does not have its own canonical NNg page; cite the principle inline alongside related articles.)

### F-pattern, layer-cake, spotted, commitment scanning patterns

Users don't read web pages — they scan them. The dominant patterns:
- **F-pattern** for text-heavy unstructured pages (eye sweeps left, second sweep slightly lower).
- **Layer-cake** for structured pages with subheadings (eye jumps subhead to subhead).
- **Spotted** for pages with strong visual anchors.
- **Commitment** when the user has already decided to engage (full read-through).

Design strategy: front-load keywords ("first 2 words" rule), use scannable subheadings, and chunk content. Don't force commitment-pattern reading on a scanning user.

Articles: [F-Shaped Pattern of Reading: Misunderstood, But Still Relevant](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/), [Text Scanning Patterns: Eyetracking Evidence](https://www.nngroup.com/articles/text-scanning-patterns-eyetracking/).

### Response Time Limits (Nielsen, classic)

- **0.1 seconds** — the limit for the user feeling the system is reacting instantaneously.
- **1 second** — the limit for the user's flow of thought to stay uninterrupted; below this, no special feedback needed.
- **10 seconds** — the limit for keeping the user's attention; beyond this, give a progress indicator and an estimate.

Article: [Response Time Limits](https://www.nngroup.com/articles/response-times-3-important-limits/).

### Trustworthiness — 4 Credibility Factors

NNg's research identified four factors that build (or destroy) trust:
1. **Design quality** — typography, layout, polish signal effort.
2. **Up-front disclosure** — pricing, policies, contact, legal — visible without demand.
3. **Comprehensive, current content** — out-of-date content destroys trust faster than old design.
4. **Connection to the rest of the web** — outbound links to authoritative sources, third-party validation.

Article: [Trustworthiness in Web Design: 4 Credibility Factors](https://www.nngroup.com/articles/trustworthy-design/).

### Aesthetic-Usability Effect

Users perceive aesthetically pleasing design as more usable. This is a real bias, not a marketing claim — but it's a *bias*, meaning it can mask real usability problems. Don't let it become a license to skimp on usability.

Article: [The Aesthetic-Usability Effect](https://www.nngroup.com/articles/aesthetic-usability-effect/).

### Hierarchy of Trust — 5 Levels of Commitment

Users commit incrementally: first their attention, then their email, then their phone number, then their card, then their direct deposit. Asking for level-5 commitment before establishing level-1 trust kills conversion.

Article: [Hierarchy of Trust: 5 Levels of Website Commitment](https://www.nngroup.com/articles/commitment-levels/).

### Why You Only Need to Test with 5 Users

For qualitative usability tests, 5 users find ~85% of usability problems. Beyond 5, additional users mostly re-find issues already known. (The math doesn't apply to quantitative studies, where you need enough for statistical power — see "5 Participants Are Okay in Qual, but Not in Quant".)

Article: [Why You Only Need to Test with 5 Users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/).

### CASTLE Framework for Productivity Apps

For workplace and productivity tools, NNg's CASTLE rubric covers:
- **C**oherent
- **A**daptable
- **S**ynergistic
- **T**rustworthy
- **L**earnable
- **E**fficient

Use as a high-level review pass for SaaS / enterprise interfaces.

Article: [CASTLE Framework for Productivity Applications](https://www.nngroup.com/articles/castle-framework/).

---

## How to compose a citation in a review

When citing in a design review:

```
[Heuristic 4 (Consistency and Standards)] The "Save" button is labeled "Save" on the form
view but "Confirm" on the modal. Pick one.
Cite: NNg, "Maintain Consistency and Adhere to Standards (Heuristic #4)" —
https://www.nngroup.com/articles/consistency-and-standards/ [G]
```

Conventions:
- Prefix the line with the principle/heuristic name in brackets.
- One actionable issue per line.
- Cite the article title + URL + type tag (R/G/RoT/OPN/EX/R&D) on the next line.
- For multi-source claims, cite multiple — e.g. one G + one R&D.
- Universal Design principles are cited the same way: `[Universal Design 4a]`.

---

## When the foundation isn't enough

This file covers the most-cited 10–15% of NNg's body of work. For specialized topics (e-commerce checkout, mobile faceted search, AR onboarding, AI chatbot patterns), open `nng-articles-index.md` and find the article in the matching category. If the topic is genuinely missing, run `scripts/update-articles.py` to refresh the index — NNg publishes ~2–4 new articles per week.
