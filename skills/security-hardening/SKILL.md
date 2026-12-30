---
name: security-hardening
description: "Finds and fixes common security vulnerabilities (OWASP Top 10) in application code and configuration. Use when handling user input, authentication, sessions, authorization, file uploads, or secrets, when a framework upgrade affects sign-in, or when the user asks for a security review or mentions OWASP, CVEs, or pentest findings."
---

# Security Hardening

## Goal
Lower the application's attack surface by finding and fixing exploitable weaknesses in code, dependencies, and configuration.

## Why
One injection flaw or leaked secret can compromise users and data. Building security checks into regular development is much cheaper than handling a breach.

## Secure Coding Patterns
- Enforce authorization on the server for every request, and deny by default. Hiding a button is not access control.
- Never put secrets in source code, logs, error messages or URLs.
- Use well-known libraries for crypto, auth and sessions. Never write your own.
- Don't assume the framework protects a route. Confirm that its session, request-forgery and escaping protections are on for this version and configuration, and state anything you couldn't verify.
- For session changes, framework or auth upgrades, or reliance on a built-in protection, see [Sessions and framework defaults](references/sessions-and-framework-defaults.md).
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
