---
name: security-hardening
description: "Finds and fixes exploitable weaknesses, such as the OWASP Top 10, in application code and configuration. Use when building or changing code that handles user input, authentication, sessions, authorization, file uploads, or secrets, when a framework upgrade affects sign-in, when fixing a reported vulnerability or pentest finding, or when the user asks for a security review, 'is this secure?', or 'can this be hacked?'."
---

# Security Hardening

## Goal
Lower the application's attack surface by finding and fixing exploitable weaknesses in code, dependencies, and configuration.

## Why
One injection flaw or leaked secret can compromise users and data. Building security checks into regular development is much cheaper than handling a breach.

## Secure Coding Patterns
Check every area the code touches, on every path that reaches it, including jobs, file downloads and websocket messages.

| Area | What to do and why |
|---|---|
| Access | Enforce it on the server for every request, and deny by default. Check that this user may act on this specific record, not only that they're signed in. Hiding a button is not access control. |
| Settable fields | Accept only the fields a caller may change, so a request can't set a role, owner or price. |
| Injection | Use parameterized queries and context-aware output encoding. Never build SQL, shell commands or HTML by joining strings. |
| File paths and uploads | Limit size, and check the type from the content, not the name. Store under a generated name where nothing can execute, and serve so the browser won't run it. Never build a path from raw input. |
| Outgoing requests to a supplied URL | Allow only expected hosts. If any host must work, resolve the name once, refuse private, loopback and cloud metadata addresses, then connect to that same checked address. Checking after connecting still lets an attacker probe internal ports. Repeat for each redirect. |
| Untrusted data formats | Never load input with a deserializer that can run code, and turn off external entities in XML. |
| Sign-in, reset and one-time codes | Limit attempts per account and per source. Make reset tokens random, single-use and short-lived, and don't reveal whether an account exists. |
| Secrets | Never put them in source code, logs, error messages or URLs. Rotate one that leaked, because deleting it doesn't undo the leak. |
| Crypto, auth and sessions | Use well-known libraries. Never write your own. |
| Framework protections | Don't assume a route is protected. Confirm that session, request-forgery and escaping protections are on for this version and configuration. |
| Known vulnerabilities | Check dependencies against an advisory source for the resolved versions. |

- Prove each fix by sending the attack and confirming it is refused, such as another user's record ID. Keep it as a test. Only attack systems you're authorized to test.
- In a security review, rank findings by what an attacker gains. Give each one a `file:line`, who can exploit it and how, and a fix. Then list the areas that were clean and those you couldn't check, so silence isn't read as safe.
- For changes to sign-in or sessions, or a framework or auth library upgrade, see [Sessions and framework defaults](references/sessions-and-framework-defaults.md).

Example in Python:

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
- Authorization checks only in the UI or the API gateway, or a record loaded by ID with no check of who owns it.
- Secrets, tokens or passwords in code, config files, logs or URLs.
- A security review that doesn't say what was left unchecked, or a fix with no test that tries the attack.
