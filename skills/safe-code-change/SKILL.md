---
name: safe-code-change
description: Safety-first implementation workflow for modifying code. Use when making code changes, refactors, migrations, dependency updates, fixes, feature work, test changes, or production-adjacent edits where preserving existing behavior, avoiding destructive actions, respecting dirty worktrees, and validating changes matters.
---

# Safe Code Change

Use this skill to make code changes without trampling existing work or creating quiet regressions. Optimize for small, reversible, well-validated edits.

## Operating Rules

- Inspect before editing. Understand project structure, conventions, package scripts, and related tests.
- Protect user changes. Check git status when relevant and never revert unrelated modifications.
- Make the smallest change that solves the problem cleanly.
- Prefer existing patterns over introducing new frameworks, abstractions, or visual systems.
- Treat generated files, lockfiles, migrations, and config changes as higher risk.
- Avoid destructive commands unless the user explicitly asks and approves.
- Validate with the narrowest meaningful tests first, then broader checks if cheap.

## Change Workflow

1. Read the failing area and nearby conventions.
2. Identify the behavioral contract: input, output, state, side effects, performance, accessibility, and security expectations.
3. Plan the minimal edit and note risky files.
4. Edit using `apply_patch` for focused single-file changes; use project tooling for generated output.
5. Run relevant checks: unit tests, type checks, lint, build, or smoke tests.
6. Inspect the diff for accidental formatting, unrelated churn, secrets, debug logs, and brittle assumptions.
7. Summarize what changed, what was validated, and any residual risk.

## Risk Radar

Pause and tighten scope when a change touches:

- Auth, permissions, payments, secrets, encryption, user data, or tenant boundaries.
- Database migrations, data backfills, schema changes, or cache invalidation.
- Build pipelines, CI, deployment, infrastructure, environment variables, or dependency versions.
- Shared components, public APIs, feature flags, localization, routing, or serialization formats.
- Concurrency, retries, idempotency, time zones, file systems, network calls, or background jobs.

For these areas, prefer an explicit before/after behavior statement and regression tests.

## Testing Strategy

Choose tests by blast radius:

- Single function fix: run the targeted test file plus type/lint if available.
- Component/UI fix: run related tests and, when practical, browser smoke verification.
- Refactor: run existing tests for affected module and compare behavior.
- Dependency update: run install, test, build, and inspect changelog/security implications when current information is needed.
- Security fix: include negative tests for unauthorized or malicious input paths.

If tests cannot run, state why and describe the next best manual verification.

## Diff Hygiene

Before finishing, check for:

- Unrelated formatting changes or file moves.
- Console logs, TODO placeholders, mock credentials, debug flags, and broad catch blocks.
- Overbroad types like `any`, disabled lint rules, skipped tests, or swallowed errors.
- Inconsistent naming, duplicated logic, dead code, and unhandled loading/error states.
- Accessibility regressions in UI work: keyboard paths, labels, focus, contrast, and reduced motion.

## Communication

In final responses, be concrete:

- State the solution first.
- List changed files only when useful.
- Include exact checks run and their result.
- Call out anything not validated.
- Suggest next steps only when they naturally help.

## References

Read `references/safety-checklist.md` before broad refactors, migration work, dependency updates, or security-sensitive edits.
