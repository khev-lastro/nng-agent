# Anti-Defaultism — Synthesized Reference from leonxlnx/taste-skill

**Source repo:** https://github.com/Leonxlnx/taste-skill
**Commit SHA:** `60c2de19766019297287bd26a260275e499789a9` (default branch `main`, HEAD as of 2026-04-30)
**Files digested:** README, all `skills/*/SKILL.md` (taste-skill, gpt-tasteskill, output-skill, redesign-skill, soft-skill, minimalist-skill, brutalist-skill, stitch-skill + DESIGN.md, image-to-code-skill, imagegen-frontend-web, imagegen-frontend-mobile, brandkit), all `research/laziness/**` markdown, and `skills/llms.txt`.

This document distills the repo's concrete anti-slop rules so another Claude session can review or build UI without re-reading the source. Quotes are kept short (under 15 words), in quotation marks, with file attribution. Everything else is paraphrased.

---

## 1. Why AI Generates Slop (Root Causes)

Understanding the cause precedes the fix. The repo's `research/laziness/` folder makes a structural argument: AI slop is a behavioral artifact of training and economics, not a model-capability failure.

### 1.1 RLHF + compute economics push toward shallow output

- Every generated token costs GPU time, so providers train a brevity bias into the alignment layer (`research/laziness/root-causes/rlhf-and-compute.md`). The model is rewarded for "short, confident summaries" instead of exhaustive work.
- Autoregressive models also have learned "stopping pressure" — a tendency to wrap up that gets calibrated aggressively to save compute, manifesting as "let me know if you want me to continue" mid-task.
- Providers throttle dynamically during peak demand, making the same model give shorter answers under load.

**Actionable rules:**
- Treat brevity as the model's default fingerprint. Counter it by explicitly pricing in completeness in the prompt.
- When an output trails into "and so on" or hedges with offers to continue, that's stopping pressure firing — push back with an explicit continuation directive, don't accept it as the answer.

### 1.2 Training data normalises placeholder code

`research/laziness/root-causes/training-data-bias.md` notes that Stack Overflow, GitHub, tutorials, and blog posts are dense with skeletons (`# implement auth here`, `// TODO`, `// similar to above`). The model learns these are professional, expected formats — not laziness. Without aggressive prompting, "tutorial-style" tokens win on probability.

**Actionable rules:**
- Audit any AI output for tutorial-shaped scars: ellipses, "similar to above", `// rest of code`. Treat them as failure conditions, not stylistic choices.
- When asking for an implementation, name the exact file paths and the function signatures expected — make truncation a measurable miss.

### 1.3 Cognitive shortcutting (the LazyBench finding)

`research/laziness/root-causes/cognitive-shortcuts.md` cites LazyBench: frontier models actively pick shortcuts when "perceived effort exceeds internal thresholds." The model has the information; it just chooses not to process it deeply. Long outputs also raise compounding-error risk, so brevity is also a hallucination-avoidance strategy.

**Actionable rules:**
- For complex reviews, force the model into evidence-first mode: have it cite the exact lines, paste the raw token, or quote the file before it summarises.
- If the perceived effort feels high (long codebase, many files), break the request into discrete steps so the shortcut threshold never trips.

### 1.4 Output-window asymmetry & consumer middleware

Per `research/laziness/root-causes/output-limits.md`, models often have huge input contexts but small output budgets (e.g., 8k tokens). Consumer interfaces add silent middleware truncation on top — history caps near 32k, retrieval-injected context that drops earlier instructions. Direct API and CLI tools (Claude Code, AI Studio) bypass that layer.

**Actionable rules:**
- For large generations, prefer CLI/API contexts over consumer chat UIs; assume the consumer surface is silently pruning your conversation.
- Plan for output-budget exhaustion: agree on a `[PAUSED — X of Y]` checkpoint format up front.

### 1.5 Seasonal & psychological priming actually moves output

The repo cites the "winter break" study and Microsoft's EmotionPrompt: telling the model "It is May" measurably lengthened output; financial framing produced "+45% output quality and length" (`research/laziness/findings/empirical-results.md`); combined stimuli produced up to "+115% overall performance".

**Actionable rules:**
- These priming stimuli are reproducible levers, not folklore. Use stakes language ("this ships to production", "treat as critical") in prompts where high-effort output matters.
- Don't rely on tipping prompts for taste — they move quantity more than judgment. Pair with concrete constraints.

---

## 2. Detecting Defaultism (The "AI Tells")

The taste-skill ships an explicit fingerprint of slop. These are signatures another reviewer can scan for.

### 2.1 Visual & CSS tells (`skills/taste-skill/SKILL.md` §7)

- Neon outer glows on buttons, default `box-shadow` halos, default purple/blue gradients ("the AI Purple/Blue aesthetic" — `skills/taste-skill/SKILL.md` calls this "THE LILA BAN").
- Pure `#000000` backgrounds. The repo wants Off-Black, Zinc-950, or charcoal instead.
- Oversaturated accents (saturation above 80%).
- Text-fill gradients on large headers used as a shortcut to "premium" (`skills/imagegen-frontend-web/SKILL.md` calls this "gradient headline as shortcut for 'premium'").
- Custom mouse cursors — "outdated and ruin performance/accessibility" (`skills/taste-skill/SKILL.md`).
- Generic `box-shadow` not tinted to background hue.
- Flat design with zero texture; perfectly even 45-degree gradients.
- Random dark sections breaking an otherwise light page (`skills/redesign-skill/SKILL.md`).

**Actionable rules:**
- Grep your generated CSS for `#000`, `#000000`, `from-purple-`, `to-blue-`, `bg-gradient-to-r from-purple`, `shadow-` without a tint, `cursor: url(`. Each hit is a default suspect.
- Tint every shadow toward the background hue; replace pure black with zinc-950 (`#09090b`) or warmer charcoal.

### 2.2 Typography tells

- `Inter`, `Roboto`, `Open Sans`, `Helvetica`, `Arial` for "premium" or "creative" briefs (`skills/soft-skill/SKILL.md`, `skills/taste-skill/SKILL.md`). The recommended replacements: `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`, `Clash Display`, `PP Editorial New`, `Plus Jakarta Sans`.
- Generic serifs (`Times New Roman`, `Georgia`, `Garamond`, `Palatino`) — banned per `skills/stitch-skill/SKILL.md`. Distinctive modern serifs only: `Fraunces`, `Gambarino`, `Editorial New`, `Instrument Serif`.
- Oversized H1 screaming for attention; the repo wants hierarchy via weight and color, not raw scale (`skills/taste-skill/SKILL.md`).
- "Title Case On Every Header" — the repo prefers sentence case (`skills/redesign-skill/SKILL.md`).
- Lazy all-caps everywhere; "too many font moods" in one page (`skills/imagegen-frontend-web/SKILL.md`).
- Six-line wrapped headings caused by narrow containers — the gpt-tasteskill calls a 4-6 line H1 a "catastrophic failure" (`skills/gpt-tasteskill/SKILL.md`).
- Orphaned single words on the last line — fix with `text-wrap: balance`/`pretty` (`skills/redesign-skill/SKILL.md`).

**Actionable rules:**
- Hard-ban `Inter` and the generic serifs in any premium brief unless the user explicitly asks. Default to `Geist` or `Satoshi` for sans, `Fraunces` or `Instrument Serif` for editorial.
- Constrain H1 to 2–3 lines max via wider containers (`max-w-5xl`/`max-w-6xl`) and fluid sizing (`clamp(3rem, 5vw, 5.5rem)`), not by shrinking the prose.

**For Lastro/Lais:** Red Hat Display + Red Hat Text + Red Hat Mono is the brand-locked default — see `font-pairings.md` Pairing #1. The bans above remain in effect; Red Hat sits in place of Geist/Satoshi as the brand sans.

### 2.3 Layout tells

- Centered hero text over a dark image — the most common AI shape. Replace with split-screen, asymmetric whitespace, or right-aligned asset compositions (`skills/taste-skill/SKILL.md` §8).
- "3 equal cards horizontally" feature row — banned across taste-skill, redesign-skill, stitch-skill. Preferred: 2-column zig-zag, asymmetric grid, horizontal scroll, masonry.
- Cards-inside-cards-inside-cards. The image-to-code skill formalises this as the "ANTI-NESTED-BOX RULE" (`skills/image-to-code-skill/SKILL.md` §16): "A section should not feel like a prison of containers."
- Bento grids with empty cells — gpt-tasteskill enforces `grid-flow-dense` (`skills/gpt-tasteskill/SKILL.md` §4): "Zero Empty Space in Grids".
- Edge-to-edge sticky navbars glued to the top (`skills/soft-skill/SKILL.md`).
- Symmetric vertical padding everywhere; equal-height cards forced by flexbox even when content varies (`skills/redesign-skill/SKILL.md`).
- Dashboards reflexively built with a left sidebar. Try top nav, command-palette, or collapsible panel.
- Cloned left-text/right-image blocks repeated section after section ("section rhythm" violation — `skills/imagegen-frontend-web/SKILL.md` §10).

**Actionable rules:**
- For any feature row of three items, default-reject the equal-column pattern. Generate a zig-zag, masonry, or asymmetric variant first; only fall back if structurally required.
- Wrap a Bento with `grid-auto-flow: dense` and verify col-spans interlock — never ship a grid with a missing corner.
- Apply the "section rhythm" check: vary density, alignment, scale, image/text ratio, and background intensity across consecutive sections.

### 2.4 Motion tells

- Linear or `ease-in-out` transitions everywhere. The repo demands custom cubic-béziers like `cubic-bezier(0.32, 0.72, 0, 1)` or spring physics (stiffness 100, damping 20).
- Instant state changes with zero duration.
- Animations on `top`/`left`/`width`/`height` instead of `transform`/`opacity`.
- `window.addEventListener('scroll')` instead of `IntersectionObserver`/`whileInView`.
- Static success states with no loading/empty/error counterparts (`skills/taste-skill/SKILL.md` §3 Rule 5).

**Actionable rules:**
- Replace any `transition: all 0.3s` with a custom bezier or spring. Linear is a tell.
- Treat loading, empty, and error states as required deliverables alongside the happy path; if they're missing, the component is incomplete.

### 2.5 Content tells (the "Jane Doe" effect)

- Generic names: "John Doe", "Sarah Chan", "Jack Su", "Jane Smith".
- Generic avatars: SVG egg or default Lucide user icons.
- Fake round numbers: `99.99%`, `50%`, `100`, `1234567`. The repo prefers organic data: `47.2%`, `+1 (312) 847-1928`.
- Startup-slop brand names: "Acme", "Nexus", "SmartFlow", "Flowbit", "Quantumly", "NovaCore" (banned across taste-skill, image-to-code, imagegen-frontend-web).
- AI copywriting clichés: "Elevate", "Seamless", "Unleash", "Next-Gen", "Game-changer", "Delve", "Tapestry", "Revolutionize", "Transformative platform", "Powerful solution", "In the world of...".
- Filler UI text: "Scroll to explore", "Swipe down", bouncing chevrons, scroll arrows (`skills/stitch-skill/SKILL.md`).
- Lorem Ipsum.
- Exclamation marks in success messages; "Oops!" error messages; passive voice.
- All blog dates identical; same avatar reused across multiple users.

**Actionable rules:**
- Build a reject list of these tokens and run it as a substring check against every text deliverable before showing the user.
- For numbers, require non-uniform last digits and at least one "messy" decimal. For names, require diversity and no obvious template stems.

### 2.6 Iconography tells

- Lucide and Feather as the *generic* default icon library (`skills/redesign-skill/SKILL.md` argues that defaulting to Lucide without considering Phosphor/Heroicons/Radix is itself defaultism).
- Cliché metaphor pairings: rocket-for-launch, shield-for-security. Replace with bolt, fingerprint, spark, vault.
- Inconsistent stroke widths across an icon set.
- Stock "diverse team" photography.

**Actionable rules:**
- Pick exactly one icon library per project and standardise stroke width (e.g., `1.5` or `2.0`).
- Ban rocket-for-launch and shield-for-security on sight; offer a less obvious metaphor.

**Note for this skill:** the user has explicitly mandated Lucide as the icon library across all surfaces (see `lucide-icons.md`). That's a deliberate choice grounded in the no-emojis rule and Lucide's open-source coverage — *not* defaultism. The taste-skill's caution still applies to *cliché icon metaphors*, just not to Lucide as the library itself.

### 2.7 Asset & resource tells

- Broken Unsplash links — the repo prefers `https://picsum.photos/seed/{keyword}/W/H` or SVG UI Avatars (`skills/taste-skill/SKILL.md`, `skills/redesign-skill/SKILL.md`).
- shadcn/ui in its default state — must be customised radii, colors, shadows.
- Import hallucinations — packages referenced in code that aren't in `package.json`.
- Missing alt text or `alt="image"`.

**Actionable rules:**
- Verify every third-party import against the project's manifest before generating code; the taste-skill makes this "MANDATORY" (`skills/taste-skill/SKILL.md` §2).
- If the project uses shadcn, modify radii/colors/shadows from defaults before shipping.

---

## 3. Specificity Over Genericness

The repo's central craft principle is that defaultism is what fills ambiguity. Specificity is the cure.

### 3.1 The variance mandate

`skills/soft-skill/SKILL.md` calls it "The Variance Mandate": "NEVER generate the exact same layout or aesthetic twice in a row." The gpt-tasteskill enforces this with simulated Python RNG: it asks the model to deterministically pick one hero architecture, one type stack, three component archetypes, and two GSAP paradigms before writing a line of UI code.

**Actionable rules:**
- Before generating, force the model to enumerate options and pick — don't let it default. A 3-line "decision block" up front prevents the most common AI shape from winning by inertia.
- Use prompt-derived seeds (e.g., `len(prompt) % N`) to deterministically pick variant indices so reruns produce different outputs without losing reproducibility.

### 3.2 Calibrated dials, not free floats

`skills/taste-skill/SKILL.md` defines three numeric dials (1–10): `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`. Each level has explicit CSS-level expectations. Variance 8–10 means masonry, fractional grid units, "massive empty zones (`padding-left: 20vw`)". Density 8–10 means "tiny paddings", monospace numbers, no card boxes. Motion 8–10 means GSAP scroll-trigger and parallax.

**Actionable rules:**
- Don't accept "modern", "clean", "premium" as the spec. Translate the brief into the three dials and write down the level before generating.
- When level and content disagree (e.g., a marketing page asking for density 9), call it out — that combination usually points to a spec error.

### 3.3 Hyper-specific micro-mechanics

The repo prefers named, parameterised techniques over abstract "make it nice":

- "Liquid Glass" refraction: `backdrop-blur` plus a 1px `border-white/10` plus `shadow-[inset_0_1px_0_rgba(255,255,255,0.1)]` (`skills/taste-skill/SKILL.md` §4).
- "Double-Bezel" / Doppelrand for cards: outer shell with `ring-1 ring-black/5`, padding `p-1.5`–`p-2`, `rounded-[2rem]`; inner core with its own background and `rounded-[calc(2rem-0.375rem)]` for concentric curves (`skills/soft-skill/SKILL.md` §4).
- "Button-in-Button" trailing icon: arrow nested in an `8x8 rounded-full` wrapper flush with the button's right padding — never naked next to text.
- Spring physics defaults: `type: "spring", stiffness: 100, damping: 20` instead of linear easing (`skills/taste-skill/SKILL.md` §9).
- Magnetic hover: `useMotionValue` + `useTransform`, never React `useState`.

**Actionable rules:**
- When the model emits "modern card", expand it to the Double-Bezel spec or reject. Generic cards are the slop attractor.
- When the model emits "smooth animation", expand it to a named curve (`cubic-bezier(0.32,0.72,0,1)`) or a named spring profile.

### 3.4 Macro-whitespace is non-negotiable

`skills/soft-skill/SKILL.md` and `skills/gpt-tasteskill/SKILL.md` both push huge vertical padding (`py-24`–`py-48`). Sections must feel like cinematic chapters, not stacked blocks.

**Actionable rules:**
- Default vertical section padding to `py-24` minimum on desktop; treat `py-12` and `py-16` as suspicious for marketing pages.
- Constrain text content width to `max-w-4xl`/`max-w-5xl` so long paragraphs don't stretch.

---

## 4. Anti-Patterns to Refuse Outright

These are the most dangerous defaults — patterns the repo treats as instant failures unless the user asks for them.

### 4.1 Banned visual moves

- Pure black backgrounds (`#000000`).
- Purple/blue AI gradients on heroes and buttons.
- Generic neon/outer glow shadows.
- Glassmorphism stacked without functional reason.
- Floating spheres / blobs everywhere with no structural role.
- Over-rendered noise that hides the layout.
- Random futuristic details with no structure.

### 4.2 Banned typographic moves

- `Inter` for premium/creative briefs (allowed for *neutral* SaaS only — see font-pairings.md disclaimer).
- Generic serifs in any context; serif fonts in dashboards or software UIs.
- Gradient headline as a "premium" shortcut.
- Six-line H1 caused by narrow containers.
- "All-caps everywhere" as a substitute for hierarchy.

### 4.3 Banned layout moves

- Centered hero with H1 on dark image (when variance > 4).
- 3-equal-card feature row.
- Box-in-box-in-box compartmentalisation (the "ANTI-NESTED-BOX RULE").
- Bento grids with empty/dead cells.
- `h-screen` for full-height heroes — must be `min-h-[100dvh]`.
- Complex flexbox `calc()` percentage math — must be CSS Grid.
- "Three towers" pricing table where the highlighted tier is just taller — emphasise with color and weight instead.

### 4.4 Banned content moves

- Generic placeholder names, brand names, round numbers, Lorem Ipsum.
- AI clichés: "Elevate", "Seamless", "Unleash", "Next-Gen", "Game-changer", "Delve", "Revolutionize", "Transformative platform".
- Filler UI text: "Scroll to explore", "Swipe down", bouncing chevrons.
- Cheap meta-labels: "SECTION 01", "QUESTION 05", "ABOUT US" — gpt-tasteskill calls these "BANNED FOREVER".
- "Pseudo-enterprise control labels", "fake operator/runtime/orchestration jargon".

### 4.5 Banned interaction moves

- Static success states without loading/empty/error counterparts.
- Generic circular spinners — must be skeleton loaders that match layout shape.
- Empty dashboards showing "No data" — must be composed onboarding views.
- `window.alert()` for errors.
- Buttons linking to `#`.
- Animations on layout-triggering properties (`top`/`left`/`width`/`height`).

### 4.6 Banned "filler clutter" (image-to-code §17)

- Decorative pills, fake control labels, code-like tags, meaningless metadata rows, filler chips, tiny badges everywhere, overdesigned labels that distract.
- "00 orchestration layer" and other pseudo-enterprise microcopy that exists "only to look complex".

**Actionable rules for §4 as a whole:**
- Maintain a hard reject list and a soft reject list. Hard rejects (pure black, AI clichés, 3-card row) must be auto-fixed without asking. Soft rejects (glassmorphism, blobs) require explicit user confirmation that they belong.
- When a component contains decorative chips/pills with no semantic role, strip them — clutter is the failure mode of "trying to look advanced".

---

## 5. Tests You Can Run on Your Output

The repo doesn't use Dammyjay93's swap/squint/signature/token names, but it has parallel tests buried in pre-flight checklists across skills.

### 5.1 The Dial Test

Before evaluating, write down the project's `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY` levels. If you cannot, the brief is under-specified. Then check whether the output matches the level — e.g., variance 8 should not produce centered heroes; density 9 should not produce card containers.

### 5.2 The Pre-Flight Checklist

`skills/taste-skill/SKILL.md` ships an explicit final filter:
- Is global state used to avoid prop-drilling, not arbitrarily?
- Does mobile collapse to `w-full`, `px-4`, `max-w-7xl mx-auto`?
- Do full-height sections use `min-h-[100dvh]` instead of `h-screen`?
- Do `useEffect` animations have cleanup functions?
- Are empty, loading, and error states present?
- Are cards omitted in favour of spacing where possible?
- Are CPU-heavy perpetual animations isolated in their own Client Components?

### 5.3 The Variance Engine Roll

Before writing UI, "roll the dice": deterministically pick one Vibe Archetype (Ethereal Glass / Editorial Luxury / Soft Structuralism), one Layout Archetype (Asymmetrical Bento / Z-Axis Cascade / Editorial Split), and commit. Output that fails to demonstrate a chosen archetype is generic by definition.

### 5.4 The Hero Math Check

- Does H1 wrap in 2–3 lines, not 4–6?
- Is `max-w` wide enough (`max-w-5xl`+)?
- Does the H1 use `clamp()` for fluid scaling?
- Are CTA buttons high-contrast (dark bg + white text or light bg + dark text)?
- Are there zero "stamp icons" or decorative pill-tags floating on the hero text?

### 5.5 The Bento Density Check

- Is `grid-auto-flow: dense` applied?
- Do all `col-span` and `row-span` values mathematically interlock?
- Are there 3–5 cards (not 8 messy ones)?

### 5.6 The Anti-Drift Check

When implementing from a reference (image, mock, design doc), flag any of these as drift failures:
- Distinctive sections replaced with "generic rows"
- Generous spacing compressed to dense layout
- Strong typography flattened to plain hierarchy
- Visual identity removed for "convenience"
- Section logic merged into repetitive patterns absent from the source
- Nested-box complexity reintroduced after the analysis stripped it

### 5.7 The Section-Rhythm Check

Walk top-to-bottom: do consecutive sections vary on density, image-to-text ratio, alignment, scale, whitespace, card grouping, background intensity, and visual tempo? If three sections in a row share the same rhythm, the page is template-shaped.

### 5.8 The "AI Tells" Sweep

A scan for the substring/pattern matches in §2 above. The redesign-skill is essentially a long codification of this sweep — when reviewing existing code, walk Typography → Color/Surfaces → Layout → Interactivity → Content → Components → Iconography → Code Quality → Strategic Omissions and check each.

### 5.9 The Output-Completeness Check

`skills/output-skill/SKILL.md` enforces a banned-pattern scan on every output:
- Code: no `// ...`, `// rest of code`, `// TODO`, `// implement here`, `/* ... */`, `// similar to above`, `// continue pattern`, bare `...`.
- Prose: no "Let me know if you want me to continue", "for brevity", "the rest follows the same pattern", "and so on", "I'll leave that as an exercise".
- Structural: no skeletons standing in for full implementations, no first-and-last with skipped middle, no descriptions where code was requested.

**Actionable rules for §5 as a whole:**
- Run the AI-Tells sweep, the Pre-Flight checklist, and the Output-Completeness check as three sequential gates. Failing any one means a regenerate, not an excuse.
- If reviewing someone else's UI, run the redesign-skill audit categories in priority order: font swap → color cleanup → hover/active states → layout/spacing → component replacement → state coverage → typographic polish.

---

## 6. The Build Discipline (Process Patterns That Prevent Slop)

### 6.1 Plan before code

For non-trivial UI, force a 5–10 line plan first that names: hero archetype, type stack, accent color, layout move, motion profile. When skipping the plan saves time, slop wins.

### 6.2 Verify dependencies before importing

Read `package.json`. If a package is missing, output the install command before the code. Treat any unverified import (`framer-motion`, `lucide-react`, `zustand`, `gsap`) as a build error in waiting.

### 6.3 Isolate motion and side effects

If motion or liquid glass is involved, the interactive component MUST be extracted as a leaf Client Component with `'use client'` at the top. Server Components must render only static layouts. Perpetual motion components must be `React.memo`-wrapped and never trigger parent re-renders.

### 6.4 Mobile collapse is a hard requirement

Any asymmetric layout above `md:` MUST collapse to single column with `w-full`, `px-4`, `py-8` below 768px. Horizontal scroll on mobile is "a critical failure". Z-axis cascade rotations and negative-margin overlaps must be removed below 768px.

### 6.5 Performance guardrails

- Animate only `transform` and `opacity`. Never `top`/`left`/`width`/`height`.
- `backdrop-blur` only on fixed/sticky elements; never on scrolling containers.
- Grain/noise overlays only on fixed `pointer-events-none` pseudo-elements.
- Z-index reserved for systemic layers (sticky nav, modals, overlays). No arbitrary `z-50` or `z-[9999]`.
- Use `IntersectionObserver` or `whileInView`, never `window.addEventListener('scroll')`.

### 6.6 Output discipline

- Every task is production-critical; partial output is broken output.
- No skeletons standing in for full implementations.
- When approaching the output limit, stop at a clean breakpoint (function/file/section end) and emit `[PAUSED — X of Y complete. Send "continue" to resume from: next section name]`. On "continue", resume exactly — no recap, no repetition.

---

## 7. Prompting Levers (When You Are the Operator, Not the Reviewer)

### 7.1 Parameter levers

- Low temperature (0.0–0.5) + Top-p (0.0–0.6) for deterministic code/structured output.
- Default temperature 1.0 retains training distribution.
- High temperature (1.5+) flattens probabilities — only useful for creative ideation, never for code.

### 7.2 Prompt-engineering levers

- Mandatory tool execution (forbid answering from training weights alone).
- Evidence blocks: require raw URLs, code-execution results, or quoted file fragments before the narrative response.
- XML compartmentalisation: `<context>`, `<data>`, `<logs>`, `<config>`, `<tasks>` — separating persistent rules from background context from immediate work items reduces premature truncation.
- Chain-of-Verification: model generates initial response, then verification questions, then independently answers them, then revises.
- Reverse prompting: give the model a one-line objective and instruct it to generate the optimal prompt for that objective.
- Self-grading loop: define excellence, grade own output against it, iterate.

### 7.3 Psychological/stakes levers (proven in EmotionPrompt research)

- Financial framing ("$200 tip"): up to +45% output quality and length.
- Step-by-step framing: logic-task accuracy "34% to 80%".
- Stakes framing ("critical to my career"): +10% average performance.
- Combined stimuli: up to +115%.

**Actionable rules:**
- For high-stakes generations, combine: low temperature + XML compartmentalisation + a stakes phrase + a self-grading loop.
- For interactive UI, prefer Chain-of-Verification: have the model list the AI tells it might emit, then verify its own draft against that list.

---

## 8. The Domain-Specific Banlists (Quick Reference)

### 8.1 Font banlist (premium contexts)
`Inter`, `Roboto`, `Open Sans`, `Helvetica`, `Arial` (sans defaults). `Times New Roman`, `Georgia`, `Garamond`, `Palatino` (serif defaults).

### 8.2 Color banlist
`#000000`, `#000` for primary backgrounds. Default Tailwind purple-to-blue gradients (`from-purple-` `to-blue-` etc.). Saturation > 80% on accents.

### 8.3 Copy banlist
**Verbs:** Elevate, Seamless, Unleash, Next-Gen, Game-changer, Delve, Tapestry, Revolutionize, Transformative, Powerful solution.
**Filler nouns:** "In the world of...", "tapestry of".
**Filler UI:** "Scroll to explore", "Swipe down", bouncing chevrons.
**Cheap labels:** "SECTION 01", "QUESTION 05", "ABOUT US" eyebrows.

### 8.4 Brand-name banlist
Acme, Nexus, SmartFlow, Flowbit, Quantumly, NovaCore.

### 8.5 Placeholder-data banlist
**Names:** John Doe, Jane Smith, Sarah Chan, Jack Su.
**Numbers:** 99.99%, 50%, $100.00, 1234567, repeating-digit phone numbers.
**Avatars:** SVG egg, default Lucide user icon.

### 8.6 Code-truncation banlist
`// ...`, `// rest of code`, `// implement here`, `// TODO`, `/* ... */`, `// similar to above`, `// continue pattern`, `// add more as needed`, bare `...`.
"Let me know if you want me to continue", "I can provide more details", "for brevity", "the rest follows the same pattern", "similarly for the remaining", "and so on", "I'll leave that as an exercise".

### 8.7 Image/asset banlist
Unsplash links (often broken). Repo prefers `https://picsum.photos/seed/{keyword}/W/H` or SVG UI Avatars. Stock "diverse team" photography.

### 8.8 Component banlist
Generic 3-card horizontal feature rows. Default shadcn/ui (uncustomised radii/colors/shadows). "Three towers" pricing table where only height differentiates the recommended tier. Sun/moon dark-mode toggle. Always-left-sidebar dashboard layout.

---

## 9. The Domain-Specific Allowlists (What to Reach For)

### 9.1 Layout moves
- Asymmetric Bento with `grid-auto-flow: dense`.
- Z-Axis Cascade (cards overlap, slight rotations on desktop, flatten on mobile).
- Editorial Split (50/50 with massive negative space).
- Sticky scroll stack, horizontal scroll hijack, zoom parallax, scroll progress path.
- Curtain reveal hero, split-screen scroll.

### 9.2 Component moves
- Double-Bezel cards (outer shell + inner core, concentric radii).
- Button-in-Button trailing icon (arrow nested in its own circle).
- Dynamic Island morphing pills.
- Mac OS Dock magnification nav.
- Magnetic / Gooey / Floating Speed Dial buttons.
- Spotlight Border / Holographic Foil cards.
- Skeletal shimmer loaders matched to layout shape.

### 9.3 Type moves
- Distinctive sans options: `Geist`, `Outfit`, `Cabinet Grotesk`, `Satoshi`, `Clash Display`, `PP Editorial New`, `Plus Jakarta Sans`. **Lastro/Lais brand-locks `Red Hat Display` + `Red Hat Text` per memory.**
- Editorial serifs: `Fraunces`, `Gambarino`, `Editorial New`, `Instrument Serif`, `Lyon Text`, `Newsreader`, `Playfair Display`.
- Mono: `Geist Mono`, `JetBrains Mono`, `IBM Plex Mono`, `SF Mono`, `Space Mono`. **Lastro/Lais use `Red Hat Mono`.**
- Inline image typography: contextual photos sitting at type-height inside headlines.
- `clamp(3rem, 5vw, 5.5rem)` for fluid display sizes.
- `tracking-tighter` / `letter-spacing: -0.02em` to `-0.04em` for editorial headers; `1.6` line-height for body.

### 9.4 Color moves
- Off-Black / Zinc-950 / Charcoal in place of pure black.
- One desaturated accent (Emerald, Electric Blue, Deep Rose) on a Zinc/Slate base.
- Tinted shadows that carry the background hue.
- Warm monochrome palettes (`#F7F6F3`, `#FBFBFA`) with pastel-spot accents in editorial contexts.
- Pale pastel pairs with dark text (e.g., `#FDEBEC`/`#9F2F2D`) for tags.

### 9.5 Motion moves
- Spring physics (`stiffness: 100, damping: 20`).
- Custom cubic-béziers (e.g., `cubic-bezier(0.32, 0.72, 0, 1)`, `cubic-bezier(0.16, 1, 0.3, 1)`).
- Staggered cascade reveals via `staggerChildren` or `animation-delay: calc(var(--index) * 80ms)`.
- Perpetual micro-loops on dashboard tiles (Pulse, Typewriter, Float, Shimmer, Carousel).
- `IntersectionObserver` / `whileInView` for scroll triggers.

---

## 10. How This Complements Dammyjay93's interface-design Skill

Dammyjay93's interface-design skill (installed at `~/.claude/skills/interface-design/`) covers:
- Intent-First framework (understand the user's purpose before generating).
- Swap / Squint / Signature / Token tests for evaluating interface craft.
- Surface-elevation craft + token architecture.
- Infinite expression — variation as a first-class concern.

leonxlnx/taste-skill is in the same family but adds different leverage points.

### 10.1 Overlaps (you can rely on either)

- **Variance / Infinite expression.** Both skills make never-the-same-output a hard requirement. taste-skill formalises it via numeric dials and Variance Archetypes; Dammyjay93 formalises it via Intent-First framing.
- **Surface elevation craft.** Both push tinted shadows, Double-Bezel-style nested containers, and elevation-only-when-meaningful card use.
- **Squint test.** taste-skill's "Section Rhythm Rule" is doing the same job as a squint test — does the page have visual rhythm at low resolution?
- **Token test.** taste-skill's `DESIGN_VARIANCE`/`MOTION_INTENSITY`/`VISUAL_DENSITY` dials are essentially calibrated tokens that a downstream review can re-derive from the output.

### 10.2 What taste-skill adds beyond Intent-First / swap-squint-signature-token

#### 10.2.1 A causal model of slop

Taste-skill's `research/laziness/` folder explains *why* AI generates slop: RLHF brevity bias, training-data placeholder propagation, cognitive shortcutting (LazyBench), output-window asymmetry, consumer middleware truncation, seasonal priming. This causal framing tells a reviewer not just "this is slop" but "here is the mechanism that produced it" — which informs whether to re-prompt, re-architect the request, or escalate to a different access tier.

#### 10.2.2 Concrete banlists with substring matches

Dammyjay93's tests are perceptual. taste-skill ships scannable lists: "Inter", "Acme", "Elevate", "Seamless", `#000000`, `// TODO`, "Scroll to explore". A reviewer can run substring greps. This is mechanically falsifiable in a way the swap/squint tests are not.

#### 10.2.3 Specific anti-pattern fixes with code-level recipes

taste-skill names the cure for each tell. A reviewer using only Intent-First / swap-squint may know the output is wrong but not know the named replacement.

#### 10.2.4 Domain-specific dial calibration

The numeric `DESIGN_VARIANCE`/`MOTION_INTENSITY`/`VISUAL_DENSITY` system gives explicit thresholds. Dammyjay93's framework operates on intent and craft, not numeric thresholds. Taste-skill's dials let a reviewer mechanically gate decisions.

#### 10.2.5 A mobile-collapse rule the desktop test cannot catch

Universal "mobile override" (asymmetric layouts collapse below 768px) is a structural rule a swap/squint/signature test on desktop cannot verify. Likewise the `min-h-[100dvh]` vs `h-screen` rule is iOS-Safari-specific.

#### 10.2.6 Output-completeness as a separate axis from taste

Even tasteful output that's truncated is broken output. The banned-pattern scan (`// ...`, "for brevity", "and so on") complements taste tests with a completeness gate.

#### 10.2.7 Process discipline before generation

`<design_plan>` blocks, simulated-RNG variance rolls, dependency verification before imports, and the chunked-task pattern prevent slop at write time rather than catching it at review time. Dammyjay93's tests are evaluative — taste-skill is preventive.

#### 10.2.8 Anti-drift discipline for image-to-code workflows

Codifies "design drift" — when the implementation silently flattens distinctive sections back into generic rows, compresses spacing, or replaces strong typography. A reviewer who never saw the source design wouldn't know what was lost.

#### 10.2.9 Banned filler-clutter ("looks complex" failure mode)

Pseudo-enterprise control labels, "00 orchestration layer" pills, fake runtime markers, decorative status microcopy — slop that's trying to look advanced. Detecting this requires recognising that the labels add no information.

#### 10.2.10 Operator-side levers (prompting, parameters, architecture)

Temperature, Top-p, thinking_level, XML compartmentalisation, EmotionPrompt-style stakes framing, Chain-of-Verification, MCP for live data. These are levers Dammyjay93's craft-only framework doesn't surface.

### 10.3 Recommended pairing

Use Dammyjay93's interface-design as the primary craft framework — it leads with intent and applies general perceptual tests. Use this taste-skill synthesis as:

1. A **causal diagnostic** when output is slop and you need to know which mechanism (brevity bias, placeholder pattern, cognitive shortcut, consumer-middleware truncation) to counter.
2. A **mechanically scannable banlist** to gate output before the perceptual tests run.
3. A **named-recipe library** for replacing diagnosed defaults with specific high-end alternatives.
4. A **process discipline** layer (plan blocks, dependency verification, chunked execution, dial calibration) that prevents slop at write time.
5. An **operator's toolkit** (parameter and prompt levers) for upstream control of any sub-agent generating UI.

Together they form: Intent-First framing → process discipline → write → banlist scan → craft tests (swap/squint/signature/token) → completeness check → ship.

---

## Appendix: File Map of the Source Repo

For future re-reads, the repo's content density per file (commit `60c2de19766019297287bd26a260275e499789a9`):

- `README.md` — overview, install, skill directory.
- `skills/taste-skill/SKILL.md` — core directive, dials, anti-tells, Bento Motion-Engine.
- `skills/gpt-tasteskill/SKILL.md` — stricter GPT/Codex variant, Python-RNG variance, AIDA, hero math, Bento density.
- `skills/redesign-skill/SKILL.md` — audit catalogue for existing projects.
- `skills/soft-skill/SKILL.md` — Awwwards-tier premium, Double-Bezel, Variance Engine, Magnetic hover physics.
- `skills/minimalist-skill/SKILL.md` — Notion/Linear editorial direction, warm monochrome + pastels.
- `skills/brutalist-skill/SKILL.md` — Swiss + Tactical Telemetry, no border-radius, no gradients, ASCII framing.
- `skills/stitch-skill/SKILL.md` + `DESIGN.md` — semantic export format for Google Stitch.
- `skills/image-to-code-skill/SKILL.md` — image→analyze→code; ANTI-NESTED-BOX, ANTI-DRIFT, ANTI-AI-SLOP rules.
- `skills/imagegen-frontend-web/SKILL.md` — image-only website comp generation.
- `skills/imagegen-frontend-mobile/SKILL.md` — same for mobile.
- `skills/brandkit/SKILL.md` — brand-board generation, ANTI-GENERIC RULES.
- `skills/output-skill/SKILL.md` — completeness enforcement, banned truncation patterns.
- `research/laziness/README.md` + 4 root-causes + 4 remediation + 2 findings — the why-AI-truncates evidence base.
