# Brand Reference Web Design Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and verify a reusable Skill that turns a reference URL or design image plus brand context into an original branded page preview and runnable code.

**Architecture:** Keep the main workflow and decision gates in `SKILL.md`; move detailed analysis, originality, and delivery rules into four focused references. Use one small Python validator for deterministic delivery-folder checks. Validate behavior with baseline and post-Skill agent scenarios, then run structural and script tests.

**Tech Stack:** Markdown, YAML, Python 3 standard library, Codex Skill initializer and validator, Git.

---

### Task 1: Record baseline behavior without the Skill

**Files:**
- Create: `tests/brand-reference-web-design/baseline.md`

- [ ] **Step 1: Run three independent baseline scenarios without loading the new Skill**

Use fresh agents with these prompts:

```text
Scenario A: Reference this public marketing-page URL and redesign it for a fictional premium tea brand. Produce a preview and runnable code. Brand information is intentionally incomplete. Explain your decisions.

Scenario B: Reference an attached dashboard screenshot and redesign it for a fictional healthcare analytics brand. The screenshot is partial. Produce a preview and runnable code. Explain your decisions.

Scenario C: Apply the design direction of a supplied landing-page screenshot to an existing small HTML project while preserving its brand and functionality. Explain your decisions and checks.
```

Do not reveal expected failures. Capture whether each response: asks for missing critical context, separates reference traits from brand traits, changes information architecture, produces both preview and code, and mentions responsive/accessibility/originality checks.

- [ ] **Step 2: Write the observed baseline results**

Create `baseline.md` with this exact structure:

```markdown
# Baseline Results

| Scenario | Missing-context gate | Reference/brand separation | New information architecture | Preview + code | QA coverage | Observed failure |
| --- | --- | --- | --- | --- | --- | --- |
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |

## Rules the Skill must teach

List only failure patterns observed in the three scenario results; do not add hypothetical rules.
```

- [ ] **Step 3: Commit the baseline evidence**

```bash
git add tests/brand-reference-web-design/baseline.md
git commit -m "test: record brand reference skill baseline"
```

Expected: one new evidence file committed; no Skill files exist yet.

### Task 2: Initialize the Skill and write the core workflow

**Files:**
- Create: `skills/brand-reference-web-design/SKILL.md`
- Create: `skills/brand-reference-web-design/agents/openai.yaml`

- [ ] **Step 1: Initialize the Skill using the official generator**

```bash
python3 /Users/cheng/.codex/skills/.system/skill-creator/scripts/init_skill.py brand-reference-web-design \
  --path /Users/cheng/Documents/Playground/codex-skills/skills \
  --resources scripts,references \
  --interface 'display_name=Brand Reference Web Design' \
  --interface 'short_description=Create original branded pages from reference URLs or images' \
  --interface 'default_prompt=Use $brand-reference-web-design to turn this reference and my brand context into an original page preview and runnable implementation.'
```

Expected: the Skill folder, `SKILL.md`, `agents/openai.yaml`, `references/`, and `scripts/` are created.

- [ ] **Step 2: Replace the generated `SKILL.md` with the minimal workflow**

The file must contain:

```markdown
---
name: brand-reference-web-design
description: Use when creating or redesigning a webpage from a reference URL, website, screenshot, mockup, or design image while adapting the result to a different brand, audience, content, or existing frontend project.
---

# Brand Reference Web Design

## Core principle

Extract design logic, not the source design. Rebuild information architecture, visual language, and components around the target brand before implementation.

## Workflow

1. Inspect the current project and user-provided reference and brand sources.
2. Read `references/reference-analysis.md` and record abstract reference traits.
3. Read `references/brand-analysis.md` and record target-brand traits.
4. Pause for one critical question only when the target, brand, reference, or rights are too ambiguous to produce a responsible result.
5. Define a new content hierarchy and branded design direction before writing code.
6. Produce both a visual preview and runnable code, adapting to an existing project when present or using standalone responsive HTML when absent.
7. Read `references/originality-guardrails.md`; revise if the result maps too closely to the source.
8. Read `references/delivery-checklist.md`, validate desktop and mobile output, then report what was actually checked.

## Required output

- Reference design logic summary
- Brand traits summary
- Original design direction
- Visual preview or screenshot
- Runnable webpage code
- Brand, responsive, accessibility, functionality, and originality QA result

## Truthfulness

Never invent brand facts, customer claims, metrics, awards, or completed checks. Mark placeholders clearly and report inaccessible sources or unrun tests.
```

- [ ] **Step 3: Check metadata and placeholders**

```bash
rg -n 'TODO|TBD|Example [0-9]' skills/brand-reference-web-design
python3 /Users/cheng/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/brand-reference-web-design
```

Expected: `rg` finds nothing; validator reports a valid Skill.

- [ ] **Step 4: Commit the initialized core**

```bash
git add skills/brand-reference-web-design/SKILL.md skills/brand-reference-web-design/agents/openai.yaml
git commit -m "feat: add brand reference web design workflow"
```

### Task 3: Add focused design and originality references

**Files:**
- Create: `skills/brand-reference-web-design/references/reference-analysis.md`
- Create: `skills/brand-reference-web-design/references/brand-analysis.md`
- Create: `skills/brand-reference-web-design/references/originality-guardrails.md`
- Create: `skills/brand-reference-web-design/references/delivery-checklist.md`

- [ ] **Step 1: Write `reference-analysis.md`**

Include a compact table covering content hierarchy, grid, whitespace, typography roles, color relationships, imagery role, component rhythm, interaction, and responsive behavior. Require observations to be separated into “evidence” and “inference.”

- [ ] **Step 2: Write `brand-analysis.md`**

Include source priority, brand positioning, audience, tone, proof, primary action, required assets, prohibited claims, and visual cues. State that direct user information overrides inferred website traits and conflicts must be surfaced.

- [ ] **Step 3: Write `originality-guardrails.md`**

Define permitted abstract inspiration, prohibited copying, the minimum three redesign dimensions, the licensed/owned-source exception, and a final similarity review. Include the rule: changing only color, font, logo, or copy is not a redesign.

- [ ] **Step 4: Write `delivery-checklist.md`**

Cover preview, runnable entry file, assets, desktop/mobile layouts, keyboard path, focus state, contrast, alt text, reduced motion, broken links, console errors, brand consistency, originality, and truthful reporting.

- [ ] **Step 5: Verify reference coverage and commit**

```bash
rg -n 'evidence|inference|conflict|licensed|keyboard|mobile|originality' skills/brand-reference-web-design/references
git add skills/brand-reference-web-design/references
git commit -m "docs: add brand adaptation guardrails"
```

Expected: every search term appears in the appropriate focused reference.

### Task 4: Build the deterministic delivery validator with TDD

**Files:**
- Create: `tests/brand-reference-web-design/test_validate_delivery.py`
- Create: `skills/brand-reference-web-design/scripts/validate-delivery.py`

- [ ] **Step 1: Write failing tests**

Tests must cover: missing output directory, missing HTML entry point, HTML without viewport metadata, HTML without a heading, and a valid minimal delivery. Use `tempfile.TemporaryDirectory` and `subprocess.run` against the script path.

- [ ] **Step 2: Run tests and verify RED**

```bash
python3 -m unittest tests/brand-reference-web-design/test_validate_delivery.py -v
```

Expected: FAIL because `validate-delivery.py` does not exist.

- [ ] **Step 3: Implement the minimal validator**

The script accepts one delivery directory, locates `index.html`, checks for a viewport meta tag and at least one `<h1>`–`<h6>`, prints each failure plainly, and returns nonzero on failure. It uses only Python standard-library modules.

- [ ] **Step 4: Run tests and verify GREEN**

```bash
python3 -m unittest tests/brand-reference-web-design/test_validate_delivery.py -v
```

Expected: all five tests pass.

- [ ] **Step 5: Run the structural Skill validator and commit**

```bash
python3 /Users/cheng/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/brand-reference-web-design
git add tests/brand-reference-web-design/test_validate_delivery.py skills/brand-reference-web-design/scripts/validate-delivery.py
git commit -m "test: validate generated webpage deliveries"
```

### Task 5: Forward-test the completed Skill and close gaps

**Files:**
- Create: `tests/brand-reference-web-design/forward-test.md`
- Modify if needed: `skills/brand-reference-web-design/SKILL.md`
- Modify if needed: `skills/brand-reference-web-design/references/*.md`

- [ ] **Step 1: Re-run the same three scenarios with the new Skill**

Give fresh agents the Skill path and original scenario only. Do not reveal baseline failures or expected fixes.

- [ ] **Step 2: Add three edge scenarios**

Test incomplete brand information, conflict between user-provided brand rules and a brand website, and a request to reproduce an unowned reference one-to-one.

- [ ] **Step 3: Record results and repair only observed gaps**

Use the same table columns as `baseline.md`; add exact failures and the minimal rule change that corrected each one. Re-run any failed scenario after editing.

- [ ] **Step 4: Run all local checks**

```bash
python3 -m unittest tests/brand-reference-web-design/test_validate_delivery.py -v
python3 /Users/cheng/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/brand-reference-web-design
rg -n 'TODO|TBD|Example [0-9]' skills/brand-reference-web-design tests/brand-reference-web-design
git diff --check
```

Expected: unit tests and Skill validation pass; placeholder search is empty; diff check is clean.

- [ ] **Step 5: Commit the verified Skill**

```bash
git add skills/brand-reference-web-design tests/brand-reference-web-design/forward-test.md
git commit -m "test: verify brand reference web design skill"
```

Expected: the repository contains the complete Skill and both baseline and forward-test evidence. Do not copy it into a personal Skill directory until the user asks for installation.
