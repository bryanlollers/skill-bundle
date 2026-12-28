---
name: security-hardening
description: "Finds and fixes common security vulnerabilities (OWASP Top 10) in application code and configuration. Use when handling user input, authentication, authorization, file uploads, or secrets, or when the user asks for a security review or mentions OWASP, CVEs, or pentest findings."
---

# Security Hardening

## Goal
Lower the application's attack surface by finding and fixing exploitable weaknesses in code, dependencies, and configuration.

## Why
One injection flaw or leaked secret can compromise users and data. Building security checks into regular development is much cheaper than handling a breach.

## Secure Coding Patterns
- Before writing or reviewing code in one of these areas, read its reference:
  - Login, sessions, access checks, password reset, JWT or OAuth: [references/auth-and-sessions.md](references/auth-and-sessions.md)
  - Accepting, processing or serving user files: [references/file-uploads.md](references/file-uploads.md)
  - Requests to a URL or host a user can influence, such as webhooks and link previews: [references/ssrf.md](references/ssrf.md)
  - Security headers, CSP, CORS or HSTS: [references/security-headers.md](references/security-headers.md)
- Enforce authorization on the server for every request, and deny by default. Hiding a button is not access control.
- Never put secrets in source code, logs, error messages or URLs.
- Use well-known libraries for crypto, auth and sessions. Never write your own.
- Use parameterized queries and context-aware output encoding. Never build SQL, shell commands or HTML by joining strings:

```python
# Vulnerable: string building lets input rewrite the query.
cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")

# Safe: the driver passes the value separately from the SQL.
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "This endpoint is internal, nobody can reach it." | Internal networks get breached, and SSRF reaches internal endpoints. Authenticate everything. |
| "The frontend already validates the input." | Attackers don't use your frontend. Validate on the server. |
| "It's only a test key." | Test keys get promoted, reused or scraped. Keep every secret out of the repo. |
| "We'll fix security before launch." | Security retrofits rarely happen and cost the most. Build it in now. |

## Red Flags
- SQL, shell commands or HTML built by joining strings with user input.
- Authorization checks only in the UI or the API gateway.
- Secrets, tokens or passwords in code, config files, logs or URLs.
- Custom crypto, token generation or password hashing.
