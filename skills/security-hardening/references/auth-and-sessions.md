# Auth and Sessions Reference

Rules for login, sessions, tokens, password reset and access checks. Use the framework's built-in features or an established library first, and use this file to check how they're set up.

Recommended hash settings, password lengths and timeouts change, so take the current values from the linked docs.

## Access checks

A valid session says who the user is, not what they may touch. The most common flaw is loading a record by ID without checking who owns it:

```python
# Vulnerable: any logged-in user can read any invoice by changing the ID.
invoice = Invoice.get(id=invoice_id)

# Safe: the query itself is limited to the caller's data.
invoice = Invoice.get(id=invoice_id, account_id=current_user.account_id)
```

- Check every path to the data: list, export, search, bulk, file download, GraphQL and background jobs.
- Take the user, tenant and role from the session, never from the request body, query or a custom header.
- Accept only named fields on create and update, so a client can't set `role` or `account_id`.
- Test with two accounts: user A must fail to read, change or delete user B's records.

Docs: [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Passwords and login

- Hash with a slow password hash, preferably Argon2id. Never use a fast hash such as SHA-256, even with a salt. Rehash old passwords at the next login.
- Require length and block known breached passwords. Don't require character types or regular password changes.
- Give the same message, and take about the same time, whether or not the account exists. This applies to login, registration and reset. Run a dummy hash when the user isn't found.
- Rate limit by account and by source. A hard lockout lets an attacker lock users out.
- Ask for the password or second factor again before changing the email, password or MFA settings.

Docs: [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [MFA](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)

## Sessions

```http
Set-Cookie: __Host-session=<random id>; Path=/; Secure; HttpOnly; SameSite=Lax
```

- Issue a new session ID at login and at every privilege change. Reusing the old one allows session fixation.
- End the session on the server at logout. Deleting the cookie doesn't stop a stolen copy.
- Set both an idle and an absolute timeout, and end other sessions after a password change.
- Don't keep session tokens in `localStorage`, where any injected script can read them.

Docs: [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

## CSRF

This applies when the browser sends credentials automatically, as it does with cookies.

- Use the framework's CSRF protection, and never change state in a `GET` request.
- `SameSite` is an extra layer, not the whole defense. Sibling subdomains count as the same site.
- Login forms need protection too.

Docs: [CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

## Password reset

- Generate the token with a cryptographic random generator. Make it single use and short-lived, and store only its hash.
- Build the link from a configured base URL, never from the request's `Host` header, or an attacker can have the token sent to their own site.
- After a reset, cancel other reset links, end existing sessions, and don't log the user in automatically.

Docs: [forgot password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html)

## JWTs

- Prefer server-side sessions for a normal web app. JWTs are hard to revoke before they expire.
- Set the accepted algorithm in code. Never take it from the token's header, and never accept `none`.
- Verify the signature, `iss`, `aud` and `exp` every time. Decoding a token doesn't verify it.
- The payload is readable by anyone, so keep secrets and personal data out of it.

Docs: [JWT best practices (RFC 8725)](https://www.rfc-editor.org/rfc/rfc8725.html)

## OAuth and OIDC

- Use the authorization code flow with PKCE. Don't use the implicit or password grants.
- Match redirect URIs exactly, with no wildcards or prefixes.
- Tie the login response to the browser that started it, using `state`, `nonce` or PKCE.
- Link an external login to an existing account only if the provider says the email is verified, and identify the user by `iss` and `sub`, not by email.

Docs: [OAuth 2.0 cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html), [OAuth security (RFC 9700)](https://www.rfc-editor.org/rfc/rfc9700.html)
