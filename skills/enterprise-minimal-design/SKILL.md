---
name: enterprise-minimal-design
description: "Premium enterprise and big-tech minimalist design direction. Use when designing or implementing polished web apps, SaaS dashboards, landing pages, internal tools, design systems, Figma screens, prototypes, UI refreshes, or frontend visuals that should feel like mature big-tech product teams: restrained, high-end, calm, precise, and not AI-generated-looking."
---

# Enterprise Minimal Design

Use this skill to create interfaces that feel expensive because they are disciplined: strong hierarchy, precise spacing, excellent typography, restrained color, purposeful motion, and almost no decorative noise.

## Design Thesis

Before building, write a one-sentence visual thesis:

`A calm, high-trust product surface with [material/texture], [primary hierarchy move], and [single accent behavior].`

If the interface cannot be summarized this way, simplify it.

## Core Principles

- Start from information architecture, not decoration.
- Use whitespace as structure, not emptiness.
- Prefer one dominant plane, one accent color, and one clear action per view.
- Make typography carry the brand: size, weight, tracking, and rhythm before gradients or shadows.
- Use borders sparingly; use alignment, spacing, and background tone first.
- Make density feel intentional. Enterprise minimal does not mean empty.
- Avoid generic SaaS cards unless the card is a real interaction or semantic container.
- Every visual effect must clarify state, depth, affordance, or hierarchy.

## Visual Language

Choose one direction per project:

- **Calm OS**: soft neutral surfaces, precise dividers, command-center layout, subtle blue or graphite accent.
- **Editorial Product**: oversized type, strong grid, sparse copy, high-quality imagery, black/white plus one refined accent.
- **Data Atelier**: dense tables/charts, crisp typography, muted status colors, strong alignment, low-chrome controls.
- **Glass/Material Light**: translucent layers only where depth helps, never as decoration soup.
- **Technical Luxury**: dark graphite or warm off-white, tiny highlights, exact spacing, motion with restraint.

## Layout Rules

- Establish a strong 8-point spacing system; use 4px only for fine optical tuning.
- Align everything to a small set of vertical axes.
- Use max widths intentionally: narrow for reading, wide for workspace, full bleed for hero/media.
- Favor sidebars, inspectors, command bars, split panes, and tables over card mosaics for product UI.
- Let primary content own the canvas; navigation should support, not perform.
- Keep section count low and transitions meaningful.

## Typography

- Avoid default-looking stacks unless the product already uses them.
- Use one expressive but professional typeface for headings and one highly readable UI face if needed.
- Recommended directions: `Aptos`, `SF Pro`, `Geist`, `Suisse-like`, `Neue Haas-like`, `IBM Plex Sans`, `Instrument Sans`, `Manrope`, `PP Neue Montreal-like`.
- Use weight contrast before color contrast.
- Tighten large headings slightly; keep body copy relaxed and readable.
- Labels should be small, confident, and consistent.

## Color

- Build from neutrals first: ink, slate, warm gray, bone, porcelain, mist.
- Pick one primary accent and one semantic palette for states.
- Use saturation sparingly. Premium enterprise color is controlled, not loud.
- Avoid purple-by-default, rainbow gradients, and overused neon glows.
- Ensure text contrast and chart distinguishability.

## Motion

- Use motion to orient, not entertain.
- Prefer subtle entrance sequencing, command palette transitions, inspector reveals, row expansion, and chart/data updates.
- Keep durations short: 120-240ms for UI, 400-700ms for hero/editorial moments.
- Respect reduced motion.
- If motion does not teach the user what changed, remove it.

## Anti-Slop Filter

Reject these patterns:

- Generic hero plus three cards plus gradient blob.
- Large rounded cards everywhere with identical shadows.
- Purple/blue SaaS gradient as brand substitute.
- Random glassmorphism panels with no depth logic.
- Fake metrics, vague marketing copy, or decorative icons that do not improve scanning.
- Too many badges, pills, chips, and floating UI ornaments.
- Centered everything.
- AI-looking screenshots: impossible dashboards, meaningless charts, inconsistent spacing.

## Implementation Guidance

When coding:

- Define design tokens first: color, type scale, spacing, radius, shadow, motion.
- Use semantic class names and CSS variables.
- Build responsive behavior intentionally for desktop and mobile.
- Preserve existing design systems when present; elevate within their constraints.
- Test hover, focus, keyboard, empty, loading, and error states.
- Use real content where possible. If placeholder content is necessary, make it plausible and concise.

## Review Rubric

Score the UI before finalizing:

- Hierarchy: can the user identify the primary action in three seconds?
- Restraint: can at least 20% of decoration be removed without losing meaning?
- Density: does the UI feel purposeful rather than sparse or cluttered?
- Craft: are spacing, alignment, type rhythm, and color consistent?
- Trust: would this feel credible inside a mature company product?
- Accessibility: contrast, focus, hit targets, and motion preferences are handled.

## References

Read `references/aesthetic-rubric.md` when doing a design review, redesign, or high-polish frontend pass.
