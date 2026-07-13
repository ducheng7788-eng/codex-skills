# Codex Skills

A small collection of reusable Codex skills for safer code changes, security review, polished product design, and brand-aware webpage creation.

## Skills

| Skill | Purpose |
| --- | --- |
| [`code-security-review`](skills/code-security-review/) | Security-focused code review for auth, authorization, data access, secrets, frontend security, dependencies, and hardening. |
| [`safe-code-change`](skills/safe-code-change/) | Safety-first code editing workflow that protects user changes, keeps diffs small, validates behavior, and avoids destructive actions. |
| [`enterprise-minimal-design`](skills/enterprise-minimal-design/) | Premium enterprise / big-tech minimalist design direction for SaaS, dashboards, landing pages, Figma screens, and polished product UI. |
| [`brand-reference-web-design`](skills/brand-reference-web-design/) | Creates an original branded webpage from a reference URL, website, screenshot, mockup, or design image, with both a visual preview and runnable code. |

## Install

Copy the skill folders into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/code-security-review ~/.codex/skills/
cp -R skills/safe-code-change ~/.codex/skills/
cp -R skills/enterprise-minimal-design ~/.codex/skills/
cp -R skills/brand-reference-web-design ~/.codex/skills/
```

Restart Codex or open a new conversation so the skills are discovered.

## Usage Examples

```text
Use code-security-review to review this PR for authorization and data leakage risks.
```

```text
Use safe-code-change to refactor this module without changing behavior, then run the relevant checks.
```

```text
Use enterprise-minimal-design to redesign this SaaS dashboard with a restrained, premium product aesthetic.
```

```text
Use brand-reference-web-design to reference this website's design logic, adapt it to my brand, and deliver an original page preview with runnable code.
```

The brand reference workflow supports:

- Reference websites and webpage URLs
- Screenshots, mockups, and design images
- Existing frontend projects or standalone responsive HTML
- Brand extraction from user materials or an official website
- Originality, responsive, accessibility, and delivery checks

## Repository Layout

```text
codex-skills/
├── README.md
└── skills/
    ├── code-security-review/
    ├── safe-code-change/
    ├── enterprise-minimal-design/
    └── brand-reference-web-design/
```

## License

No license has been added yet. If you plan to publish this repository for public reuse, choose a license intentionally, such as MIT or Apache-2.0.
