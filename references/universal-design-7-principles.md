# Universal Design — The 7 Principles

**Source:** Centre for Excellence in Universal Design — https://universaldesign.ie/about-universal-design/the-7-principles
**Originated:** 1997, by a working group led by Ronald Mace at North Carolina State University.

This is the **floor** for any interface, product surface, or user-facing artifact reviewed or built with this skill. Every output should be checked against all seven. When citing in a review, name the principle by number ("fails 4b — insufficient contrast against ambient surroundings").

---

## How to use these principles in a review

For each principle, ask:
1. **Where does this design satisfy it?** Name the specific element.
2. **Where does it fail it?** Name the specific element and which sub-guideline (e.g. "1b") it violates.
3. **What's the lowest-cost fix?** Don't propose rewrites when a token swap solves it.

If the design fails three or more principles, the design is broken regardless of how visually polished it is. Surface this directly to the user.

---

## Principle 1: Equitable Use

> The design is useful and marketable to people with diverse abilities.

**Guidelines:**
- 1a. Provide the same means of use for all users: identical whenever possible; equivalent when not.
- 1b. Avoid segregating or stigmatizing any users.
- 1c. Provisions for privacy, security, and safety should be equally available to all users.
- 1d. Make the design appealing to all users.

**Common UI failures:** "Accessibility mode" toggles that move screen-reader users to a degraded UI (1a, 1b). CAPTCHA puzzles with no audio or cognitive alternatives (1a). "Accessibility statement" buried in the footer instead of being a first-class part of the product (1d).

---

## Principle 2: Flexibility in Use

> The design accommodates a wide range of individual preferences and abilities.

**Guidelines:**
- 2a. Provide choice in methods of use.
- 2b. Accommodate right- or left-handed access and use.
- 2c. Facilitate the user's accuracy and precision.
- 2d. Provide adaptability to the user's pace.

**Common UI failures:** Forms that auto-advance and prevent re-checking (2d). Touch targets sized for one-handed reach but only on the right side (2b). Single-input search with no filter alternative (2a). Required fast-decision modals with countdowns (2d).

---

## Principle 3: Simple and Intuitive Use

> Use of the design is easy to understand, regardless of the user's experience, knowledge, language skills, or current concentration level.

**Guidelines:**
- 3a. Eliminate unnecessary complexity.
- 3b. Be consistent with user expectations and intuition.
- 3c. Accommodate a wide range of literacy and language skills.
- 3d. Arrange information consistent with its importance.
- 3e. Provide effective prompting and feedback during and after task completion.

**Common UI failures:** Jargon-heavy labels (3c). Decorative animations that overshadow primary actions (3d). Silent success states with no feedback (3e). "Innovative" navigation patterns that violate platform convention without payoff (3b).

---

## Principle 4: Perceptible Information

> The design communicates necessary information effectively to the user, regardless of ambient conditions or the user's sensory abilities.

**Guidelines:**
- 4a. Use different modes (pictorial, verbal, tactile) for redundant presentation of essential information.
- 4b. Provide adequate contrast between essential information and its surroundings.
- 4c. Maximize "legibility" of essential information.
- 4d. Differentiate elements in ways that can be described (i.e., make it easy to give instructions or directions).
- 4e. Provide compatibility with a variety of techniques or devices used by people with sensory limitations.

**Common UI failures:** Color-only status indication (4a — must add icon, label, or shape). Body text below WCAG AA contrast (4b). Icon-only nav with no label or tooltip (4a, 4d). Custom controls that don't expose ARIA roles (4e).

---

## Principle 5: Tolerance for Error

> The design minimizes hazards and the adverse consequences of accidental or unintended actions.

**Guidelines:**
- 5a. Arrange elements to minimize hazards and errors: most used elements, most accessible; hazardous elements eliminated, isolated, or shielded.
- 5b. Provide warnings of hazards and errors.
- 5c. Provide fail safe features.
- 5d. Discourage unconscious action in tasks that require vigilance.

**Common UI failures:** Destructive actions placed adjacent to common actions, same color, same size (5a, 5d). No undo for delete (5c). Confirmation dialogs that train users to click-through (5d — better: type-to-confirm for truly destructive actions). Error messages that say "an error occurred" without warning specifics (5b).

---

## Principle 6: Low Physical Effort

> The design can be used efficiently and comfortably and with a minimum of fatigue.

**Guidelines:**
- 6a. Allow user to maintain a neutral body position.
- 6b. Use reasonable operating forces.
- 6c. Minimize repetitive actions.
- 6d. Minimize sustained physical effort.

**Common UI failures:** Bulk actions hidden behind per-row menus, forcing N clicks instead of 1 (6c). Drag-and-drop required with no keyboard alternative (6b). Long form flows with no autosave or progress preservation (6d). Hover-only menus on touch devices (6b).

---

## Principle 7: Size and Space for Approach and Use

> Appropriate size and space is provided for approach, reach, manipulation, and use regardless of user's body size, posture, or mobility.

**Guidelines:**
- 7a. Provide a clear line of sight to important elements for any seated or standing user.
- 7b. Make reach to all components comfortable for any seated or standing user.
- 7c. Accommodate variations in hand and grip size.
- 7d. Provide adequate space for the use of assistive devices or personal assistance.

**Common UI failures (translated to digital):** Touch targets under 44×44 px (7c — Apple HIG / WCAG 2.5.5). Critical CTAs in the top-right of mobile, beyond thumb reach (7b). Modals that don't allow keyboard or screen-reader navigation around them (7d). Tiny dismiss buttons on toasts that disappear in 3 seconds (7a, 7c).

---

## Translating Universal Design from physical to digital

The original principles target physical product and architectural design. Common digital translations to keep in mind when reviewing software:

| Physical concept | Digital equivalent |
|---|---|
| Right-/left-handed access (2b) | Touch target placement for both thumb-zones; left-aligned and right-aligned variant where workflow allows |
| Reach (7b) | Thumb-zone and pointer-distance from focus; Fitts's Law applied to pointer distance |
| Grip size (7c) | Touch target ≥ 44×44 px; spacing between adjacent targets |
| Neutral body position (6a) | Avoid forced precision; allow long-press, voice, keyboard, mouse equivalents |
| Sensory limitations (4e) | Screen reader, switch control, voice control, high-contrast modes — never disabled by custom controls |
| Stigma (1b) | "Easy mode" toggles that visibly degrade the UI for accessibility users are stigmatizing — design the equitable path as default |

---

## Output format when citing

When recommending a fix, cite by principle:
> *"Principle 4a (Perceptible Information): the status uses color alone (red dot for 'overdue'). Add a Lucide `alert-triangle` glyph and a text label so the meaning survives color-blindness, monochrome printing, and grayscale screen captures."*
