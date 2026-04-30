# IBM Carbon — Cell-Level Component Patterns

**Source:** IBM Carbon Design System — https://carbondesignsystem.com
**Use this reference for:** pills, status indicators, tags, badges, and small visual elements that live inside table cells, navbars, list items, and other dense surfaces.

This file does not replace Carbon's full component library — it captures the patterns that recur most in dashboards, admin tools, and SaaS surfaces. For anything not covered here (full Data Tables, complex forms, layout primitives), go to the Carbon docs directly.

**Why Carbon for these specific components:** Carbon's tag and pill systems have been validated against scanning behavior, density tradeoffs, and accessibility at IBM enterprise scale. Reinventing them rarely produces better output. Adapt the *pattern* to the project's token system rather than blind-copying Carbon's exact colors.

---

## Table of contents

1. [Tags](#1-tags) — categories, filters, multi-select pills
2. [Status pills (Tags with status)](#2-status-pills) — connection / state indication
3. [Notification badges](#3-notification-badges) — counts on icons
4. [Inline notifications](#4-inline-notifications) — banners inside cells / regions
5. [Toast notifications](#5-toasts) — transient status
6. [Buttons inside cells](#6-cell-buttons) — kebab menus, row actions
7. [Tag color semantics](#7-tag-color-semantics)
8. [Density rules](#8-density-rules)

---

## 1. Tags

**When to use:** categorize, filter, label, or group content. Multiple tags can apply to one item.

**Key Carbon variants:**

| Variant | Use case | Visual |
|---|---|---|
| **Filled** (default) | Static categorization that rarely changes | Solid background, strong contrast |
| **Outline** | Filterable / interactive tags the user can toggle | Transparent fill, 1px border |
| **Dismissible** | Tags the user can remove (e.g., active filters) | Includes Lucide `x` (12px) on the right |
| **Selectable** | Tags that toggle between states (chip-style filtering) | Hover/active states must be obvious |

**Anatomy:**
- Padding: `4px 8px` (small), `4px 12px` (medium). Carbon defaults to medium.
- Type: 12px (small) or 14px (medium), weight 400. Avoid bold inside tags — bold belongs to status pills (see §2).
- Border radius: full pill (`border-radius: 999px`) for tags acting as labels; `4px` for tags acting as table-cell categorical indicators (less playful, more data-grid feeling). Pick one and stick to it within a surface.
- Icon (optional): Lucide 12px, leading-aligned, with 4px gap to text. Never trailing on dismissible tags except the dismiss `x`.

**Rules of thumb:**
- Don't exceed 5 tags per row in a data grid — at 6+, switch to a "tag chip cluster" with `+N more` overflow.
- For filterable tags, the active state must be visually distinct from hover (Carbon uses background color shift, not just opacity).
- Hex codes: defer to project tokens. Map Carbon's `tag-background-cool-gray` etc. to your own neutral scale.

---

## 2. Status pills

**When to use:** communicate the *current state* of a record, process, or system. One pill per status — never two competing pills.

**Status color semantics (Carbon convention — adapt to your tokens):**

| Semantic | Color family | Use case |
|---|---|---|
| Critical / Error | Red | Failed builds, expired contracts, system errors |
| Warning | Yellow / amber | Approaching deadline, deprecated, needs attention |
| Success / Active | Green | Healthy, completed, online, paid |
| Informational | Blue | Pending review, in progress, queued |
| Neutral | Gray | Inactive, draft, archived, unknown |
| Special | Purple / teal (project-specific) | Reserve for one product-specific state, e.g. "in review by AI" |

**Anatomy:**
- Same padding/radius rules as tags.
- Type weight 500 (semi-bold) — heavier than category tags so status reads first.
- Leading dot indicator (`6px` filled circle in matching color) OR a leading Lucide icon (12px). Pick one convention per surface and apply uniformly.
- Use Lucide icons for richer status meaning: `check-circle` (success), `alert-triangle` (warning), `x-circle` (error), `clock` (pending), `pause-circle` (paused), `archive` (archived), `circle-dashed` (draft).

**Rules of thumb:**
- One status pill per row — never stack multiple statuses for the same record. If you need to communicate two dimensions (e.g., "active" + "trial expiring"), use one status pill + one informational tag.
- Status pill goes in its own column in tables, not inline with the title. Mixing degrades scannability.
- Avoid using status pills for things that aren't truly states — "Recommended" is a tag, not a status.

---

## 3. Notification badges

**When to use:** count of unread / pending items overlaid on a parent element (icon, nav item, tab).

**Carbon convention:**
- Solid filled circle, 16–18px diameter for large badges, 8px for the unfilled "presence dot" with no count.
- Background: usually red (urgent attention) or brand accent (notifications).
- Type: 11px, bold, white. Single digit shown as number; 10–99 shown as `99`; 100+ shown as `99+`.
- Position: top-right corner of the parent, slightly outside the parent's bounding box (anchor at `right: -4px, top: -4px`).
- Never use a count badge to indicate count of less than 1 — show the unfilled dot or nothing.

**Accessibility requirement (Universal Design 4a):** the count must also be exposed to screen readers via `aria-label="3 unread notifications"`. The visual badge alone is not enough.

---

## 4. Inline notifications

**When to use:** persistent status messages within a region of the UI (e.g. "This dataset hasn't synced in 24h" above a table; "Your trial expires in 3 days" inside a sidebar).

**Anatomy:**
- Full-width block within its container.
- 4px left border in semantic color + matching tint background (5–8% saturation).
- Leading Lucide icon (16px) in semantic color.
- Bold title + plain description.
- Optional dismiss `x` (Lucide) in top-right + optional inline action button.

**Rules of thumb:**
- Use sparingly — 2+ inline notifications stacked feels broken.
- Dismissible: only when the message is informational and not actionable. Errors and warnings should not be dismissible until resolved.

---

## 5. Toasts

**When to use:** transient feedback after a user action ("Saved", "Settings updated", "Failed to upload"). Auto-dismiss after 3–5 seconds for success/info; stay until dismissed for errors.

**Anatomy:**
- Floating card, top-right or bottom-right of viewport (pick one per app).
- Same icon + color semantics as inline notifications.
- Width: 320–400px.
- Optional action button on the right ("Undo" for destructive, "View" for informational).

**Rules of thumb (Universal Design 5b, 5c):** Errors must include what went wrong and what the user can do about it. "Something went wrong" is not a usable toast. Always include the affected item ("Failed to save 'Q4 forecast'").

---

## 6. Cell buttons

**When to use:** row-level actions inside table cells.

**Recommended pattern:**
- Hide actions until row hover (reduces visual noise) — but expose them by default on touch devices and when the row is focused via keyboard.
- For 1–2 actions: inline icon buttons (Lucide, 16px, 32×32 hit area).
- For 3+ actions: kebab menu (`lucide:more-vertical`) opening a dropdown.
- For the primary destructive action (delete): require a confirmation, prefer type-to-confirm for truly irreversible actions (Universal Design 5d).

---

## 7. Tag color semantics

**Avoid color overload:** more than 5 distinct tag colors on a single screen makes the surface feel like a clown car. Use neutral gray for the bulk of categorical tags and reserve color for status (§2).

**Do:**
- Map your tokens to Carbon's semantic color names (`success`, `warning`, `danger`, `info`, `neutral`).
- Reserve "purple" or "teal" for one product-specific concept (e.g. AI-related state).

**Don't:**
- Assign one color per category as a default. Color should mean *status* or *priority*, not just identity.
- Use red for non-error states. Red is reserved for critical/error in Carbon convention. (Universal Design 3b — be consistent with user expectations.)

---

## 8. Density rules

Carbon supports three density levels — `sm`, `md`, `lg`. Pick one per surface:

| Density | Row height (table) | Tag size | Use case |
|---|---|---|---|
| Compact (`sm`) | 32px | 20px | Power-user tools (trading terminals, dev consoles) |
| Default (`md`) | 40px | 24px | Standard SaaS dashboards |
| Comfortable (`lg`) | 48px | 28px | Onboarding, tutorial flows, low-frequency surfaces |

Don't mix densities on the same surface — even two competing densities feel broken.

---

## When to leave Carbon

Carbon is right for **enterprise, dense, data-heavy surfaces.** It is *not* right for:
- Marketing landing pages (use frontend-design skill instead)
- Consumer/lifestyle products that need personality (Carbon is intentionally neutral — adopt its information architecture, but apply your own color/type expression)
- Highly graphical surfaces (data viz dashboards, design tools)

The decision of "is this a Carbon surface" should be made *before* you reach for a pill or status. If the answer is no, document why in the project's `system.md` (interface-design skill convention) so the decision compounds.

---

## Citation format in reviews

When applying a Carbon pattern in a review:
> *"Status column uses color alone — fails Carbon convention and Universal Design 4a. Switch to filled status pill with leading Lucide icon and text label, mapped to existing semantic tokens. Carbon ref: https://carbondesignsystem.com/components/tag/usage"*
