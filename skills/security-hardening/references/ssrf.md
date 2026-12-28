# SSRF Reference

Server-side request forgery happens when a user can influence where the server sends a request. It exposes internal services and cloud credentials. Look for webhooks, link previews, imports from a URL, image proxies, PDF or screenshot renderers, and OIDC or XML features that fetch URLs.

Docs: [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

## Choose the approach

1. **Avoid taking a URL.** Accept an ID or a choice, and look up the destination on the server.
2. **Known destinations:** allow an exact list of hosts. Never match by prefix, suffix or substring, because `example.com.evil.com` passes.
3. **Any public host, such as webhooks:** check the resolved address, connect to that same address, and restrict outbound traffic on the network too.

## Fetching any public URL

Checking a hostname and then passing the URL to an HTTP client isn't safe. The client resolves the name again, and the second answer can be an internal address (DNS rebinding). Resolve once, check every address, and connect to the checked one:

```python
import http.client, ipaddress, socket, ssl
from urllib.parse import urlsplit

PUBLIC_IPV6 = ipaddress.ip_network("2000::/3")   # leaves out NAT64 and other IPv4-carrying ranges
SIX_TO_FOUR = ipaddress.ip_network("2002::/16")  # inside it, but can carry an internal IPv4 address
PROVIDER_INTERNAL = {ipaddress.ip_address("168.63.129.16")}  # Azure platform; add your provider's

def is_public(address: str) -> bool:
    ip = ipaddress.ip_address(address)
    ip = getattr(ip, "ipv4_mapped", None) or ip      # ::ffff:127.0.0.1 -> 127.0.0.1
    if ip.version == 6 and (ip not in PUBLIC_IPV6 or ip in SIX_TO_FOUR):
        return False
    if ip in PROVIDER_INTERNAL:
        return False
    return ip.is_global and not ip.is_multicast      # not the same as "not is_private"

def fetch_public(url: str, max_bytes: int = 1_000_000) -> tuple[int, bytes]:
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.port not in (None, 443):
        raise ValueError("URL not allowed")
    found = socket.getaddrinfo(parts.hostname, 443, type=socket.SOCK_STREAM)
    addresses = [entry[4][0] for entry in found]
    if not addresses or not all(is_public(a) for a in addresses):
        raise ValueError("URL not allowed")

    conn = http.client.HTTPSConnection(parts.hostname, timeout=5)
    raw = socket.create_connection((addresses[0], 443), timeout=5)   # the checked address
    try:
        # The certificate is still checked against the hostname.
        conn.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=parts.hostname)
        path = (parts.path or "/") + (f"?{parts.query}" if parts.query else "")
        conn.request("GET", path)
        response = conn.getresponse()                # http.client never follows redirects
        body = response.read(max_bytes + 1)
        if len(body) > max_bytes:
            raise ValueError("Response too large")
        return response.status, body
    finally:
        conn.close()
        raw.close()
```

The 5-second timeout applies to each network operation, so also set an overall time limit on the job that calls this.

## Rules

- **Redirects:** turn them off, or run every check again on each new URL. A public URL can redirect to an internal one.
- **Address checks:** use a maintained library, not string or regex checks. `127.0.0.1` can also be written as `2130706433`, `0x7f.1` or `::ffff:127.0.0.1`.
- **Provider addresses that look public:** some cloud platforms serve internal endpoints on a public address, such as Azure's `168.63.129.16`. Address libraries don't know about these, so check the provider's docs and block them by hand.
- **One parser:** build the request from the same parsed parts you checked. Two parsers can disagree about the host in one URL.
- **Proxies:** an outbound HTTP proxy resolves names itself, so the check has to happen in the proxy.
- **Headless browsers and renderers** load subresources and follow redirects on their own, so code checks can't protect them. Isolate them on the network.
- **Responses:** don't return raw responses, headers or detailed connection errors to the user. They reveal what's on the internal network.
- **Credentials:** never forward the user's cookies or internal tokens to a user-supplied URL.

## Test both directions

- **Internal addresses are refused,** including through a hostname that resolves to one.
- **A normal hostname still works.** A mistake in a custom DNS lookup can break every delivery while all the "refused" tests pass. Check the exact arguments and return format the HTTP client expects, because it may ask for a list of addresses instead of one.
- **You don't need a public server to test delivery.** Run a local HTTPS server with a throwaway certificate, inside the test script itself, so it stops when the script ends. In a test or a scratch copy only, make the hostname resolve to it, trust that certificate, and let the address check accept loopback. Leave the lookup and connection code unchanged, because that's what you're testing. Never add a bypass to the real code, or send test requests to someone else's server.
- **Don't call it finished until one delivery has arrived.** If you really can't run that test, say first in your summary that delivery is untested.

## Network layer

- Block outbound traffic from the service to internal ranges and to the cloud metadata address. This still works when the code check has a bug.
- Require the session-token version of the cloud provider's metadata service, and give the service a role with minimal permissions.
