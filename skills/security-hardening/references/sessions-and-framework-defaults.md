# Sessions and Framework Defaults

For changing how users stay signed in, or for relying on protection a framework provides, including after a framework or auth library upgrade.

## Session handling

- Issue a new session identifier at sign-in and whenever privileges change, so an identifier planted earlier is useless.
- Make sign-out, password changes and account disabling end the session on the server. Clearing the cookie alone leaves a copied session working.
- Self-contained signed tokens stay valid until they expire unless something checks for revocation. Keep them short-lived, or keep a server-side record that can be revoked.
- Set session cookies as `Secure` and `HttpOnly`, with a deliberate `SameSite` value and the narrowest domain and path that work.
- Give sessions both an idle limit and an absolute limit.

## Protection you may be assuming

| Protection | Confirm |
|---|---|
| Cross-site request forgery | Is it on for this kind of route? It matters wherever the browser attaches credentials by itself, as with cookies. `SameSite` helps but isn't a full replacement. |
| Output escaping | Which contexts does it cover? Automatic HTML escaping usually doesn't make URLs, inline scripts or styles safe. Look for raw-HTML escape hatches. |
| Authorization | Does a new route deny by default, or is it open until someone adds a check? Do background jobs, file downloads and websocket messages go through the same check? |
| Request binding | Can a client set fields the form never showed, such as a role or owner? |

## Changing it in a live system

- During a gradual deploy, old and new versions may read each other's sessions. Check that both understand the cookie format, signing key and stored data.
- When rotating a signing key, accept the old key for verification until sessions signed with it expire, unless it leaked. If it leaked, revoke them.
- Decide whether signing everyone out is acceptable, and say so in the change if it will happen.

## Stack-specific considerations

Look into only the behavior the task touches, for the version that is actually resolved.

- Which defaults does this version set for cookies, forgery protection and escaping, and does the project's configuration or middleware override them?
- Does middleware order matter, and does the new route sit behind the right parts of it?
- For an upgrade, did cookie names, serialization, signing or hashing change, and does that end existing sessions?

An existing route that looks the same doesn't prove the protection applies. Test it: send a request with no token, another user's identifier, or an ended session, and confirm it is refused.
