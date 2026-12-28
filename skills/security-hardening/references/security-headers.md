# Security Headers Reference

Headers limit the damage from a bug. They don't replace output encoding or access checks. Set them in one place, such as middleware or the web server, so that error pages and static files get them too.

Browser support and recommended values change, so check them in the [OWASP HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) docs.

## Starting point

```http
Content-Security-Policy: script-src 'nonce-<random>' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'
Strict-Transport-Security: max-age=<seconds>
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

- Add `Cache-Control: no-store` to responses with personal or sensitive data.
- Use `frame-ancestors` to control framing. Add `X-Frame-Options: DENY` only for old browsers.
- Remove `X-XSS-Protection` or set it to `0`. It's obsolete and can cause problems of its own.

## Content Security Policy

- Generate a new random nonce for every response, and have the template add it to its own script tags. Don't add nonces by rewriting the finished HTML, because injected scripts would get one too.
- A cached page reuses its nonce, so use hashes for static or cached pages.
- Never add `'unsafe-inline'` or `'unsafe-eval'` to `script-src` to silence an error. Move inline handlers such as `onclick` into script files.
- Avoid long lists of allowed domains. One allowed CDN that hosts a vulnerable library is enough to bypass the policy.
- Roll it out with `Content-Security-Policy-Report-Only`, fix what it reports, then enforce it.

Docs: [OWASP CSP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), [MDN CSP guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)

## CORS

CORS loosens the browser's protection. It isn't access control, and it doesn't stop requests from outside a browser.

```python
# Vulnerable: every site can read responses as the logged-in user.
response.headers["Access-Control-Allow-Origin"] = request.headers["Origin"]
response.headers["Access-Control-Allow-Credentials"] = "true"

# Safe: exact matches only.
response.headers["Vary"] = "Origin"      # add to any existing Vary value
origin = request.headers.get("Origin")
if origin in {"https://app.example.com"}:
    response.headers["Access-Control-Allow-Origin"] = origin
    response.headers["Access-Control-Allow-Credentials"] = "true"
```

- Match the whole origin. Suffix checks and loose regexes let `evil-example.com` through.
- Never allow the `null` origin. Sandboxed frames can send it.
- If no other site needs to read the API, don't send CORS headers at all.

Docs: [MDN CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)

## HSTS

HSTS is hard to undo. Browsers remember it for the whole `max-age`, and users can't click past a certificate error.

- Start with a short `max-age`, then raise it once HTTPS works everywhere.
- Add `includeSubDomains` only after checking that every subdomain supports HTTPS, including internal ones.
- Don't add `preload` without the domain owner's agreement. Getting off the browsers' built-in list is slow.

Docs: [MDN HSTS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)
