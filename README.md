# nng-agent

A Claude Code skill for evidence-based design reviews and builds. Grounds every design decision in cited evidence — Nielsen Norman Group articles, the Universal Design 7 Principles, IBM Carbon component patterns, Lucide iconography, and an explicit anti-defaultism / anti-AI-slop banlist — instead of vibes, defaults, or "it's clean."

## What it does

When you ask Claude Code to review or build an interface (a dashboard, admin panel, settings page, table, form, etc.), this skill:

- Walks a 10-lens design-decision checklist before generating
- Runs an anti-defaultism scan on the output (banned: pie charts, AI-card cliché, 3-equal-card rows, generic placeholder copy, decorative title icons, etc.)
- Cites Nielsen Norman Group articles by type tag (R / G / RoT / OPN / EX / R&D)
- Runs a Universal Design 7-principle audit
- Surfaces options with confidence percentages whenever a directional call is below 70%
- Forces Lucide icons (no emojis as UI)
- Refuses pie / donut charts; routes to ranked horizontal bars

It composes with Dammyjay93's [`interface-design`](https://github.com/dammyjay93/interface-design) skill — `nng-agent` supplies *evidence*, `interface-design` supplies *visual craft*.

## Install

```bash
cd ~/.claude/skills && git clone https://github.com/khev-lastro/nng-agent.git
```

Restart Claude Code (or reload skills). The skill auto-triggers on prompts like *redesign this page*, *review this dashboard*, *what font should I use*, *is this AI-slop*, etc.

## File map

| File | Purpose |
|---|---|
| `SKILL.md` | Entry point — load on trigger |
| `references/nng-foundations.md` | NNg 10 heuristics + recurring principles |
| `references/nng-articles-index.md` | 270+ NNg articles indexed by topic |
| `references/universal-design-7-principles.md` | Accessibility/usability floor |
| `references/anti-defaultism.md` | Synthesized AI-slop banlist (sourced from leonxlnx/taste-skill) |
| `references/anti-ai-slop-patterns.md` | Project-specific lessons — AI-card cliché, suggestion stacks, etc. |
| `references/data-viz-decision-tree.md` | Chart selection by data type / question |
| `references/carbon-cell-components.md` | IBM Carbon patterns for pills/status/tags |
| `references/lucide-icons.md` | Icon mappings + no-emojis rule |
| `references/font-pairings.md` | Font pairing recipes by vibe column |
| `references/design-decision-checklist.md` | The 10 lenses |
| `references/confidence-framework.md` | Surfacing options when uncertain |
| `references/review-template.md` | Output format |
| `design-references/` | User-curated library of competitor / benchmark precedents (scaffolding) |
| `scripts/self-review.py` | Monthly self-evaluation snapshot |
| `scripts/update-articles.py` | NNg article index refresh |

## Adapt before using

A few of the rules are calibrated for the original author's brand context:

- **Rule 5** in `SKILL.md` mandates Red Hat Display/Text/Mono for "Lastro and Lais brand surfaces." If you're not building Lastro or Lais surfaces, override or delete this rule and replace it with your own brand-locked font.
- **`lais-copywriter`** is referenced in the *Composing with other skills* section. That skill is private; ignore that bullet unless you also have a brand voice skill installed.
- **`design-references/`** is empty scaffolding. Curate your own Mobbin / Awwwards / competitor library here; the README inside explains the format.

Everything else is generally applicable.

## Self-review

The skill ships with a monthly self-evaluation:

```bash
python scripts/self-review.py
python scripts/update-articles.py --apply
```

The first writes an advisory report to `self-review/YYYY-MM-DD-self-review.md` snapshotting surface area, NNg index size, and references library. The second discovers new NNg articles and flags stale URLs. Both are advisory — you decide what to tweak.

## License

No license declared yet. Treat as personal-use only until one is added.

## Feedback

Issues and PRs welcome. The skill is meant to evolve as new AI-slop patterns and NNg articles surface.
