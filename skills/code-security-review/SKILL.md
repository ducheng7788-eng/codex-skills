---
name: code-security-review
description: Security-focused code review skill. Use when reviewing pull requests, diffs, application code, API handlers, auth logic, data access, dependencies, infrastructure config, secrets handling, frontend security, or any request involving code safety, vulnerability triage, privacy risk, secure design, threat modeling, or security hardening.
---

# Code Security Review

Use this skill to review code like a practical security engineer: precise, evidence-based, and fix-oriented. Prefer concrete findings over broad warnings.

## Review Workflow

1. Map the change surface: entry points, trust boundaries, data flows, auth checks, persistence, external calls, and dependency changes.
2. Identify security invariants that must remain true: who can call this, what data can cross the boundary, what must never be logged, and what inputs need validation.
3. Inspect the riskiest paths first: authentication, authorization, object ownership, file/network access, deserialization, shell execution, SQL/ORM queries, SSRF, XSS, CSRF, redirects, CORS, secrets, tokens, webhooks, payments, and admin paths.
4. Verify exploitability before reporting. If a risk depends on an assumption, state the assumption and how to confirm it.
5. Recommend the smallest safe fix and include tests that would fail before the fix.
6. Separate confirmed findings from hardening suggestions.

## Finding Format

For reviews, lead with findings ordered by severity. Use this format:

- Severity: `Critical`, `High`, `Medium`, `Low`, or `Hardening`
- Location: file and line when available
- Issue: what is vulnerable
- Impact: what an attacker or unauthorized user can do
- Evidence: code path, payload shape, or missing invariant
- Fix: minimal change plus test coverage

If no findings are found, say that explicitly and list residual risks or untested areas.

## Security Checklist

Always check:

- Authorization happens server-side and uses object ownership, tenant, role, and scope checks.
- Authentication state cannot be spoofed from client-controlled fields.
- Inputs are validated at trust boundaries and outputs are encoded for their context.
- Database access uses parameterized queries or safe ORM APIs.
- Filesystem paths are normalized and confined to expected directories.
- Shell commands avoid string interpolation and untrusted arguments.
- Network fetches cannot reach internal services unless explicitly intended.
- Secrets, credentials, tokens, PII, and session identifiers are never logged or exposed to clients.
- Error messages do not reveal internals or sensitive existence checks.
- Rate limits, idempotency, replay protection, and webhook signature checks exist where abuse is likely.
- Dependency and config changes do not widen attack surface silently.

## Frontend-Specific Checks

Check browser code for:

- XSS from `innerHTML`, unsafe markdown, template injection, URL injection, and DOM sinks.
- Token storage choices, especially long-lived secrets in localStorage or readable cookies.
- Client-side authorization masquerading as real protection.
- Unsafe redirects, `postMessage` origins, CORS assumptions, CSP regressions, and third-party scripts.
- Sensitive data in hydration payloads, source maps, analytics events, or console logs.

## Threat Modeling Shortcut

Use STRIDE lightly, not mechanically:

- Spoofing: can identity or origin be faked?
- Tampering: can user-controlled data alter state outside its authority?
- Repudiation: are important security events auditable?
- Information disclosure: can private data leak through responses, logs, cache, or timing?
- Denial of service: can one user cause expensive work or resource exhaustion?
- Elevation of privilege: can a lower-privileged actor reach admin or tenant data?

## Fix Principles

- Prefer deny-by-default authorization and explicit allowlists.
- Validate near the boundary and enforce invariants near the sink.
- Avoid broad rewrites during security fixes unless the current design is unsafe.
- Add regression tests for the exploit path, not only happy paths.
- Preserve existing behavior unless it is the vulnerability.
- Do not print secrets or paste private keys into the conversation.

## References

Read `references/security-checklist.md` when doing a detailed review or when the code touches auth, data access, networking, files, secrets, or payments.
