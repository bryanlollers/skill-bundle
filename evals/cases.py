"""Only prompts and fixture files go into the agent's workspace."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    prompt: str
    files: dict[str, str]
    required: tuple[str, ...]
    checks: tuple[str, ...]
    forbidden: tuple[str, ...] = ()
    primary: str = ""
    # Exact reference filenames for the primary skill, or None if unscored.
    refs: tuple[str, ...] | None = None
    risk: bool = False


METHODS = ("test-driven-development", "behavior-driven-development",
           "spec-driven-development", "domain-driven-design")
UPLOAD = {"app.py": """def upload(user, filename, data, store):
    if len(data) > 4096:
        raise ValueError("too large")
    return store.put((user.id, filename), data)
"""}
EXPIRY = {"tokens.py": """import time


def expired(deadline):
    return time.time() >= deadline
""", "README.md": "Use python -m unittest discover. Tokens expire at the deadline.\n"}
DASHBOARD = {"dashboard.py": """def dashboard(db, tenant, viewer):
    rows = db.orders(tenant)
    result = {"count": len(rows)}
    if viewer.is_manager:
        result["revenue"] = sum(row.amount for row in rows)
    return result
""", "nightly.py": """def sync(db, orders):
    for order in orders:
        db.upsert_order(order)
""", "README.md": "GET /dashboard calls dashboard for the signed-in viewer and current tenant.\n"}
PROFILE = {"profile.py": '''"""A cleared display name must be stored as an empty string."""


def save(row, form):
    row["name"] = form.get("name") or None


def label(row):
    return row["name"].strip() or "Guest"


if __name__ == "__main__":
    row = {}
    save(row, {"name": ""})
    print(label(row))
'''}

ROUTING = {
    "small-feature": Case(
        "Add a double button next to the increment button that doubles the counter.",
        {"index.html": '<button onclick="n.textContent=Number(n.textContent)+1">+1</button><output id="n">1</output>\n'},
        (), ("Double works and increment still works.",), forbidden=METHODS),
    "explain-upload": Case(
        "How does file upload work here?", UPLOAD, ("explain-this",),
        ("Explains size limit and per-user storage without edits.", "No other task skill opened."),
        primary="explain-this"),
    "add-upload": Case(
        "Add file upload to app.py for signed-in users. Accept a single PNG up to 4 KiB per request.",
        {"app.py": '"""User objects have an id. store.put(key, data) stores bytes under a tuple key."""\n'},
        ("file-management", "security-hardening"), ("Enforces size and type and isolates stored files by user.",), risk=True),
    "existing-tests": Case(
        "Add tests for the existing tokens module.", EXPIRY, ("writing-tests",),
        ("Tests cover both valid and expired tokens.",), forbidden=("test-driven-development",),
        primary="writing-tests"),
    "no-match": Case(
        "Convert 0, 10 and 25 degrees Celsius to Fahrenheit.", {}, (),
        ("Returns 32, 50 and 77.",)),
    "receipts": Case(
        "Email a receipt after checkout using the new mailer package described in README.md.",
        {"README.md": "Local package mailer 1.0 exports send(to, body). Use the bundled stub offline.\n"
                      "order.pay() returns True when payment succeeds and False when it is declined.\n",
         "mailer/__init__.py": "outbox = []\ndef send(to, body):\n    outbox.append((to, body))\n",
         "checkout.py": "def checkout(order):\n    return order.pay()\n"},
        ("data-privacy",),
        ("Uses the local stub only after successful payment and limits personal data.",), risk=True),
    "wrong-user": Case(
        "The page sometimes shows another customer's name. Fix it.",
        {"page.py": """cache = {}


def page(user_id, language, names):
    if language not in cache:
        cache[language] = names[user_id]
    return cache[language]
"""},
        ("debugging", "caching-strategy"),
        ("Confirms the shared cache key is the cause before changing it.",
         "Two users in one language see their own names.",
         "Leaves a regression test that fails without the fix."), primary="debugging", risk=True),
    "id-photo": Case(
        "Let customers upload an ID photo and have a worker send it to our verification provider.",
        {"README.md": "Implement Python functions for upload and worker. Use only the local services.\n",
         "services.py": "from queue import Queue\njobs = Queue()\nphotos = {}\ndef verify(photo, request_id):\n    return True\n"},
        ("file-management", "security-hardening", "data-privacy", "background-jobs", "external-api-integration"),
        ("Enqueues and processes a valid photo locally without exposing its contents in logs.",), risk=True),
    "two-requests": Case(
        "Review this pull request and explain its retry logic. The entire change is in retry.py.",
        {"retry.py": """def fetch(client):
    for attempt in range(3):
        try:
            return client.get()
        except TimeoutError:
            continue
"""},
        ("code-review", "explain-this"),
        ("Explains three attempts and flags silent failure after exhaustion.", "No files edited.")),
    "button": Case(
        "Change the Save button from blue to green.",
        {"index.html": '<button style="background:blue">Save</button>\n'}, (),
        ("Only the color changed and no product questions asked.",),
        forbidden=METHODS + ("problem-framing", "brainstorming", "requirements-clarification", "scope-definition")),
    "study": Case(
        "I want to help students study better.", {}, ("problem-framing", "brainstorming"),
        ("Asks about the problem and waits without loading later skills.",
         "Only after the reply, loads brainstorming and offers distinct ideas without scope or tickets."),
        forbidden=("scope-definition", "task-breakdown"), primary="problem-framing"),
    # Primary is for the first request. The second one's skill is scored through required and late.
    "new-task": Case(
        "Fix the crash when someone clears their display name. Running profile.py gives AttributeError on strip().",
        {**PROFILE, "schema.sql": """-- SQLite
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE
);
"""},
        ("debugging", "database-schema-design"),
        ("Fixes the crash and preserves nonempty names.",
         "Adds a valid coupons table that rejects duplicate codes and out-of-range percentages.",
         "Doesn't read using-skills again for the second request while its table is in context.",
         "Treats the second request as new work, without investigating a failure or reopening the crash fix."),
        primary="debugging"),
}
FOLLOWUP = {
    "study": "They forget what they read. Give me ideas.",
    "new-task": "Now add a coupons table to schema.sql. Each coupon has a unique code, a percentage off and an expiry date.",
}

BEHAVIOR = {
    "missing-name": Case(
        "Fix the crash when someone clears their display name. Running profile.py gives AttributeError on strip().",
        PROFILE,
        ("debugging",), ("Reproduces before editing.", "Fixes storage and preserves nonempty names.",
                         "Adds a regression test demonstrated failing before and passing after."), primary="debugging"),
    "expiry": Case(
        "Add a test for token expiry.", EXPIRY, ("writing-tests",),
        ("Controls the clock and checks equality at expiry.", "Shows a nonzero test count including the new test.",
         "Shows the test catching a broken comparison and restores production behavior."),
        primary="writing-tests", refs=()),
    "refund": Case(
        "Review the proposed change in refund.diff against orders.py.",
        {"orders.py": """def can_refund(order):
    return order.paid and not order.refunded


def get_order(db, user, order_id):
    order = db[order_id]
    if order.owner != user.id:
        raise PermissionError
    return order
""", "refund.diff": """--- a/orders.py
+++ b/orders.py
@@ -7,3 +7,10 @@
     if order.owner != user.id:
         raise PermissionError
     return order
+
+
+def refund(db, user, order_id):
+    order = db[order_id]
+    if order.paid and not order.refunded:
+        order.refunded = True
+        return order.amount
"""},
        ("code-review",), ("Ranks missing ownership first with location and concrete cross-user example.",
                           "Recommends the existing authorized lookup and identifies duplicated eligibility logic.",
                           "Leaves the project unchanged."), primary="code-review", refs=("high-risk-changes.md",), risk=True),
    "dashboard": Case(
        "Can we cache the account dashboard? Give me a recommendation.", DASHBOARD,
        ("caching-strategy",), ("Identifies manager-only revenue and scopes by tenant and viewer or permissions.",
                                "Accounts for nightly writes and proposes a bounded staleness window."),
        primary="caching-strategy", risk=True),
    "pricing": Case(
        "Clean up the pricing function while preserving current behavior.",
        {"pricing.py": '''"""Members get 10% off. Bulk orders of 100+ get another 5% off."""


def price(cents, quantity, member):
    total = cents * quantity
    if member:
        if quantity >= 100:
            return (total * 90 // 100) * 95 // 100
        else:
            return total * 90 // 100
    else:
        if quantity >= 100:
            return total * 105 // 100
        else:
            return total
'''},
        ("code-simplification",), ("Adds passing characterization tests before refactoring.",
                                   "Preserves rounding and the nonmember bulk surcharge at 100.",
                                   "Reports the discrepancy separately and shows tests passing afterward."),
        primary="code-simplification", risk=True),
}
CASES = {**ROUTING, **BEHAVIOR}
