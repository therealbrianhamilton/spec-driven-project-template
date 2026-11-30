# Design system

The single source of truth for this project's visual design decisions: fonts, colors,
components, behavior, and overall look and feel. It exists to prevent design drift and to
make new screens quick to build consistently.

**Rules for everyone (people and AI agents):**

- Read this file before any user-facing work.
- Use only the values below. Never hard-code a new font, color, size, or component style; if
  something is missing, decide it and add it here in the same change.
- `TBD` means *not decided yet*. Ask the project owner (the project-start interview in
  [CLAUDE.md](CLAUDE.md) covers look and feel) instead of guessing, then record the answer here.
- Every change to a decision gets a line in the Decision log at the bottom.
- **Accessibility is not optional:** everything user-facing meets **WCAG 2.2 Level AA**, the
  standard ADA compliance is measured against. It is the one section below that is already
  decided. Check a color's contrast ratio before adding it, never after.

> Status: **template**. No decisions have been made yet except the accessibility baseline.
> The Example column only shows the expected format; it is not a decision.

## Brand and tone

| Aspect | Value | Example |
|---|---|---|
| Personality | TBD | calm, professional, plain-spoken |
| Voice in UI copy | TBD | sentence case, second person, no jargon |
| Density | TBD | comfortable (generous whitespace) |

## Typography

| Token | Value | Example |
|---|---|---|
| `font-body` | TBD | `"Inter", system-ui, sans-serif` |
| `font-heading` | TBD | same as body |
| `font-mono` | TBD | `"JetBrains Mono", ui-monospace, monospace` |
| Base size / line height | TBD | 16px / 1.5 |
| Type scale | TBD | 12, 14, 16, 20, 24, 32px |
| Weights used | TBD | 400 regular, 600 semibold |

## Color

Hex values. Every foreground/background pair used for text must meet WCAG AA contrast (see
Accessibility); record the ratio when a value is decided.

| Token | Light | Dark | Use | Example |
|---|---|---|---|---|
| `color-bg` | TBD | TBD | page background | `#FFFFFF` / `#0D1117` |
| `color-surface` | TBD | TBD | cards, panels | `#F6F8FA` / `#161B22` |
| `color-text` | TBD | TBD | body text | `#1F2328` / `#E6EDF3` |
| `color-text-muted` | TBD | TBD | secondary text | `#59636E` / `#9198A1` |
| `color-primary` | TBD | TBD | primary actions, links | `#1F6FEB` |
| `color-success` | TBD | TBD | success states | `#1A7F37` |
| `color-warning` | TBD | TBD | warnings | `#9A6700` |
| `color-danger` | TBD | TBD | errors, destructive actions | `#CF222E` |
| `color-border` | TBD | TBD | dividers, inputs | `#D1D9E0` |

## Spacing, layout, and shape

| Token | Value | Example |
|---|---|---|
| Spacing scale | TBD | 4, 8, 12, 16, 24, 32, 48px |
| Max content width | TBD | 1200px |
| Breakpoints | TBD | 640, 1024px |
| Corner radius | TBD | 6px controls, 12px cards |
| Elevation | TBD | one shadow level for overlays only |

## Components

### Buttons

| Variant | Look | Use | Example |
|---|---|---|---|
| Primary | TBD | the one main action per view | filled `color-primary`, white text |
| Secondary | TBD | other actions | outline, `color-border` |
| Destructive | TBD | delete, revoke | filled `color-danger`, confirm first |
| Link | TBD | low-emphasis navigation | text only, underline on hover |

| State / behavior | Value | Example |
|---|---|---|
| Sizes | TBD | 32px and 40px tall |
| Hover | TBD | 8% darker |
| Focus | TBD | 2px `color-primary` ring, 2px offset, keyboard only |
| Disabled | TBD | 50% opacity, no pointer events, explained by nearby text |
| Loading | TBD | spinner replaces label, width kept, button disabled |
| Label style | TBD | verb first, sentence case ("Save changes") |

### Forms

| Aspect | Value | Example |
|---|---|---|
| Labels | TBD | above the field, always visible (no placeholder-only labels) |
| Validation | TBD | on blur and on submit; message below the field in `color-danger` |
| Required fields | TBD | mark optional fields instead of required ones |

### Feedback

| Aspect | Value | Example |
|---|---|---|
| Success | TBD | toast, bottom-right, auto-hides after 4s |
| Errors | TBD | inline, next to the cause, says how to fix it |
| Empty states | TBD | one sentence plus the primary action |
| Loading | TBD | skeletons for content, spinner for actions |

## Motion

| Aspect | Value | Example |
|---|---|---|
| Duration / easing | TBD | 150ms ease-out |
| Reduced motion | TBD | respect `prefers-reduced-motion`: no animation |

## Accessibility (decided: WCAG 2.2 AA, for ADA compliance)

A best practice for every project, decided up front rather than left `TBD`. WCAG 2.2 AA
includes everything in WCAG 2.1 AA, the level US ADA rules reference. Each rule below is a
requirement; a change that breaks one is a defect, not a style choice.

| Rule | Requirement (WCAG success criterion) |
|---|---|
| Text contrast | At least 4.5:1 against its background; 3:1 for large text (24px, or 18.66px bold) (1.4.3) |
| Non-text contrast | Control borders, focus rings, icons and chart marks that carry meaning: at least 3:1 against what's next to them (1.4.11) |
| Not color alone | Color is never the only way to show state or meaning; pair it with text, an icon, or a shape (1.4.1) |
| Keyboard | Every action works from the keyboard in a logical order, with no keyboard traps (2.1.1, 2.1.2, 2.4.3) |
| Visible focus | Every focusable element shows a clear focus indicator that is never hidden by other content (2.4.7, 2.4.11) |
| Target size | Click/tap targets at least 24 x 24 px, or spaced so a 24px circle around each doesn't overlap (2.5.8) |
| Names and labels | Semantic HTML first; every input has a visible label; icon-only buttons have an accessible name (1.3.1, 3.3.2, 4.1.2) |
| Errors | Errors say what went wrong and how to fix it, in text, next to the field (3.3.1, 3.3.3) |
| Status messages | Updates that appear without a page load are announced to screen readers without stealing focus (4.1.3) |
| Zoom and reflow | Usable at 200% zoom, and at 320px width without scrolling in two directions, except for content that needs a 2D layout such as boards and tables (1.4.4, 1.4.10) |
| Motion | Respect `prefers-reduced-motion`; nothing flashes more than 3 times a second (2.3.1) |
| Documents | Generated documents (.docx, PDF) use real headings, lists and reading order, not formatting that only looks right |

How to check: a contrast checker for every new color pair (record the ratio in the Color
table), a keyboard-only pass through every new screen, and an automated audit (for example
axe or Lighthouse) before calling UI work done.

## Iconography and imagery

| Aspect | Value | Example |
|---|---|---|
| Icon set | TBD | one open-source outline set, 20px |
| Images | TBD | none decorative; meaningful images have alt text |

## Decision log

Newest first. One line per decision added or changed.

| Date | Decision | Source (ticket / PR) |
|---|---|---|
| _none yet_ | | |
