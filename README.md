# Codex Skills

A small collection of local Codex skills for safer coding workflows and premium enterprise design direction.

## Skills

| Skill | Purpose |
| --- | --- |
| `code-security-review` | Security-focused code review for auth, authorization, data access, secrets, frontend security, dependencies, and hardening. |
| `safe-code-change` | Safety-first code editing workflow that protects user changes, keeps diffs small, validates behavior, and avoids destructive actions. |
| `enterprise-minimal-design` | Premium enterprise / big-tech minimalist design direction for SaaS, dashboards, landing pages, Figma screens, and polished product UI. |

## Install

Copy the skill folders into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/code-security-review ~/.codex/skills/
cp -R skills/safe-code-change ~/.codex/skills/
cp -R skills/enterprise-minimal-design ~/.codex/skills/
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

## Repository Layout

```text
codex-skills/
├── README.md
└── skills/
    ├── code-security-review/
    ├── safe-code-change/
    └── enterprise-minimal-design/
```

## License

No license has been added yet. If you plan to publish this repository for public reuse, choose a license intentionally, such as MIT or Apache-2.0.
