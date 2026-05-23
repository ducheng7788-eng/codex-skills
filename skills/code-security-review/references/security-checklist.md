# Security Review Checklist

## High-Risk Code Patterns

- Auth bypass: route handlers missing middleware, optional auth paths, role checks in UI only, trusting `userId`, `tenantId`, `isAdmin`, or price fields from the request body.
- IDOR/BOLA: fetching objects by ID without checking ownership, organization, team, workspace, or project membership.
- Injection: raw SQL, string-built shell commands, dynamic eval, unsafe template rendering, LDAP/noSQL query objects built from request data.
- SSRF: URL fetchers, webhooks, image importers, PDF generators, metadata fetchers, callback URLs, and integrations that accept arbitrary URLs.
- File risk: path traversal, archive extraction, unrestricted uploads, MIME sniffing gaps, public bucket writes, user-controlled filenames.
- Secret leakage: logs, errors, analytics, source maps, browser bundles, CI output, crash reports, and screenshots.
- Webhook risk: missing signature verification, no timestamp tolerance, no replay protection, non-idempotent processing.
- Crypto/session risk: weak random values, homegrown crypto, missing cookie flags, session fixation, long-lived reset tokens.

## Test Ideas

- Unauthorized user cannot read, update, delete, or infer another user's object.
- Lower-privileged role receives 403 for admin actions.
- Malformed input returns controlled validation errors without stack traces.
- Dangerous payloads are encoded or rejected: `<script>`, `javascript:`, path traversal, SQL metacharacters, internal URLs.
- Webhooks reject invalid signatures, stale timestamps, and duplicate event IDs.
- Logs and API responses do not include tokens, secrets, or sensitive PII.

## Severity Guide

- Critical: direct remote code execution, auth bypass for broad data, secret exfiltration, payment/account takeover.
- High: tenant/user data breach, privilege escalation, destructive unauthorized actions, exploitable injection.
- Medium: limited data exposure, missing replay/rate limit on sensitive flow, unsafe defaults with plausible exploit path.
- Low: defense-in-depth gap, limited hardening, low-impact information leak.
- Hardening: useful improvement without a demonstrated exploit path.
