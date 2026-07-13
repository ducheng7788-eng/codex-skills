---
name: brand-reference-web-design
description: Use when creating or redesigning a webpage from a reference URL, website, screenshot, mockup, or design image while adapting the result to a different brand, audience, content, or existing frontend project.
---

# Brand Reference Web Design

Extract design logic, not the source design. Rebuild information architecture, visual language, and components around the target brand before implementation.

## Workflow

1. Inspect the current project before editing. Preserve its framework, behavior, content constraints, and user changes.
2. Inspect every supplied reference. For a URL, use an available browser or fetch tool; if access fails, ask for a screenshot. For an image, inspect the actual file rather than guessing from its filename.
3. Read `references/reference-analysis.md`. Record abstract reference traits, separating visible evidence from inference.
4. Read `references/brand-analysis.md`. Record target-brand facts, user-stated constraints, inferred traits, conflicts, audience, message, and primary action.
5. Ask one critical question only when missing reference, brand, page purpose, rights, or project context would materially change the result. Otherwise continue and label assumptions.
6. Define a new content hierarchy and brand-led design direction before writing code. Do not map source sections one-to-one.
7. Produce both a visual preview and runnable code. Adapt to the existing project when present; otherwise create lightweight responsive HTML that opens directly.
8. Read `references/originality-guardrails.md`. Compare the result with the source and revise any overly similar structure, composition, component, copy, or proprietary visual.
9. Read `references/delivery-checklist.md`. Validate desktop and mobile rendering, functionality, accessibility, brand fit, and originality. Run `scripts/validate-delivery.py <output-dir>` for standalone HTML deliveries.
10. Report only checks actually performed and clearly identify placeholders, inaccessible sources, and unverified behavior.

## Required output

- Reference design logic summary
- Brand traits summary, with facts separated from inference
- Original brand-led design direction
- Visual preview or screenshot
- Runnable webpage code
- Brand, responsive, accessibility, functionality, and originality QA result

Do not stop after a plan or promise future delivery when the user asked for generation. Continue through preview, implementation, and validation unless blocked by missing required input or authority.

## Quick decisions

| Situation | Action |
| --- | --- |
| Existing frontend project | Follow its stack and modify the smallest safe surface. |
| No project or framework preference | Create standalone responsive HTML/CSS/JS. |
| Brand source conflicts with the user's explicit brief | Surface the conflict; the user's confirmed direction wins. |
| Reference is missing or inaccessible | Request the source or screenshot; offer to proceed from the written description. |
| User requests a one-to-one copy of an unowned design | Preserve the experience goal but redesign the expression. |
| User owns or is authorized to reproduce the source | Respect the stated authorization scope while still checking brand and quality. |

## Common mistakes

- Copying section order and only changing colors, fonts, logo, or copy.
- Treating inferred brand traits as confirmed facts.
- Inventing testimonials, customer logos, awards, metrics, clinical claims, or product capabilities.
- Showing only a mockup without runnable code, or only code without a visual preview.
- Claiming responsive, accessibility, or interaction checks that were not run.
