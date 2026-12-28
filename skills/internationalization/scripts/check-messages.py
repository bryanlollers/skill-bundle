#!/usr/bin/env python3
"""Finds missing keys and mismatched placeholders across JSON locale files.

Usage:
    python check-messages.py --style <style> <reference.json> <locale.json>...

The first file is the reference, usually the source language. Files can be flat
({"a.b": "..."}) or nested ({"a": {"b": "..."}}).

Styles (required, because they conflict with each other):
    icu     {name} and {count, plural, one {...} other {...}}
    single  {name}, with no plural or quoting syntax
    double  {{name}}
    printf  %s, %d, %1$s, %(name)s

Fails on: a missing key, an empty translation, placeholders that differ from the
reference, invalid ICU syntax, and a key that appears twice in one object.
Only warns about keys that aren't in the reference.

Plural keys that use suffixes (item_one, item_other) are compared as a group,
because languages need different forms. Each language must have the _other form.
The script doesn't check that a language has every plural form it needs.

Exit codes: 0 no problems, 1 problems found, 2 bad input.
Uses only the Python 3 standard library. Reads the files and changes nothing.
"""
import argparse
import json
import re
import sys

SUFFIX = re.compile(r"(.+)_(zero|one|two|few|many|other)")
PRINTF = re.compile(
    r"%(?:%|(?:\((?P<name>[^)]+)\)|(?P<index>\d+)\$)?[-+0#]*\d*(?:\.\d+)?"
    r"(?:hh|h|ll|l|z)?(?P<type>[sdiufFeEgGxXoc@]))"
)


class IcuError(ValueError):
    pass


class IcuParser:
    """Collects argument names from an ICU message, including nested ones."""

    def __init__(self, text):
        self.text, self.pos, self.names = text, 0, set()

    def parse(self):
        self.message(nested=False)
        return self.names

    def peek(self):
        return self.text[self.pos] if self.pos < len(self.text) else ""

    def message(self, nested):
        while self.pos < len(self.text):
            char = self.peek()
            if char == "'":
                self.quote()
            elif char == "{":
                self.pos += 1
                self.argument()
            elif char == "}":
                if nested:
                    return
                raise IcuError("unexpected '}'")
            else:
                self.pos += 1
        if nested:
            raise IcuError("missing '}'")

    def quote(self):
        # '' is a literal apostrophe. '{ starts quoted text, up to the next single '.
        following = self.text[self.pos + 1 : self.pos + 2]
        if following == "'":
            self.pos += 2
        elif following and following in "{}":
            self.pos += 1
            while self.pos < len(self.text):
                if self.text.startswith("''", self.pos):
                    self.pos += 2
                elif self.peek() == "'":
                    self.pos += 1
                    return
                else:
                    self.pos += 1
        else:
            self.pos += 1

    def word(self):
        match = re.compile(r"\s*([^\s,{}]*)\s*").match(self.text, self.pos)
        self.pos = match.end()
        return match[1]

    def expect(self, char):
        if self.peek() != char:
            raise IcuError(f"expected '{char}' at position {self.pos + 1}")
        self.pos += 1

    def argument(self):
        name = self.word()
        if not name:
            raise IcuError("placeholder with no name")
        self.names.add(name)
        if self.peek() == ",":
            self.pos += 1
            kind = self.word()
            if kind in ("plural", "select", "selectordinal"):
                self.expect(",")
                self.options(name)
            elif self.peek() == ",":
                self.style()
        self.expect("}")

    def options(self, name):
        found = set()
        while self.peek() not in ("}", ""):
            selector = self.word()
            if selector.startswith("offset:"):
                if selector == "offset:":
                    self.word()
                continue
            if not selector:
                raise IcuError(f"option with no name in '{name}'")
            found.add(selector)
            self.expect("{")
            self.message(nested=True)
            self.expect("}")
            self.word_gap()
        if "other" not in found:
            raise IcuError(f"'{name}' has no 'other' option")

    def word_gap(self):
        while self.peek().isspace():
            self.pos += 1

    def style(self):
        # Number, date and time formats: skip to the closing brace.
        depth = 0
        while self.pos < len(self.text):
            char = self.peek()
            if char == "}" and depth == 0:
                return
            depth += (char == "{") - (char == "}")
            self.pos += 1


def printf_names(text):
    names, position = set(), 0
    for match in PRINTF.finditer(text):
        if match["type"] is None:
            continue
        kind = {"i": "d"}.get(match["type"], match["type"])
        if match["name"]:
            names.add(f"%({match['name']}){kind}")
        else:
            if not match["index"]:
                position += 1
            names.add(f"%{match['index'] or position}${kind}")
    return names


def placeholders(text, style):
    if style == "icu":
        return IcuParser(text).parse()
    if style == "printf":
        return printf_names(text)
    pattern = r"\{\{\s*-?\s*([^{},]+?)\s*(?:,[^{}]*)?\}\}" if style == "double" else r"\{\s*([^{}]+?)\s*\}"
    return set(re.findall(pattern, text))


def load(path):
    duplicates = []

    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                duplicates.append(key)
            result[key] = value
        return result

    with open(path, encoding="utf-8-sig") as file:
        data = json.load(file, object_pairs_hook=pairs)
    if not isinstance(data, dict):
        raise ValueError("the top level must be an object")
    messages = {}
    flatten(data, "", messages)
    return messages, duplicates


def flatten(value, key, messages):
    if isinstance(value, (dict, list)):
        items = value.items() if isinstance(value, dict) else enumerate(value)
        for name, child in items:
            flatten(child, f"{key}.{name}" if key else str(name), messages)
    else:
        messages[key] = value


def group(messages, plural_bases):
    """Map each key, or plural group, to its {full key: text}."""
    groups = {}
    for key, value in messages.items():
        match = SUFFIX.fullmatch(key)
        name = f"{match[1]}_*" if match and match[1] in plural_bases else key
        groups.setdefault(name, {})[key] = value
    return groups


def find_plural_bases(messages):
    """A base counts as plural when it has _other and at least one more form."""
    forms = {}
    for key in messages:
        if match := SUFFIX.fullmatch(key):
            forms.setdefault(match[1], set()).add(match[2])
    return {base for base, found in forms.items() if "other" in found and len(found) > 1}


def collect(texts, style):
    """Return (placeholder names, errors) for the messages in one group."""
    names, errors = set(), []
    for key, text in texts.items():
        if text is None or (isinstance(text, str) and not text.strip()):
            errors.append(f"EMPTY {key}")
        elif isinstance(text, str):
            try:
                names |= placeholders(text, style)
            except IcuError as error:
                errors.append(f"SYNTAX {key}: {error}")
    return names, errors


def check(reference, locale, style):
    errors, warnings = [], []
    bases = find_plural_bases(reference)
    expected, actual = group(reference, bases), group(locale, bases)
    for name, source in expected.items():
        required = f"{name[:-2]}_other" if name not in source else name
        translated = actual.get(name, {})
        if required not in translated:
            errors.append(f"MISSING {required}")
        if not translated:
            continue
        names, problems = collect(translated, style)
        errors += problems
        source_names, source_problems = collect(source, style)
        if problems or source_problems:
            continue
        details = []
        if source_names - names:
            details.append("lacks " + ", ".join(sorted(source_names - names)))
        if names - source_names:
            details.append("adds " + ", ".join(sorted(names - source_names)))
        if details:
            errors.append(f"PLACEHOLDERS {name}: {'; '.join(details)}")
    for name, texts in actual.items():
        if name not in expected:
            warnings += [f"warning: EXTRA {key}" for key in texts]
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--style", required=True, choices=("icu", "single", "double", "printf"))
    parser.add_argument("reference")
    parser.add_argument("locales", nargs="+", metavar="locale")
    args = parser.parse_args()
    # Keep going on consoles that can't print every character.
    sys.stdout.reconfigure(errors="backslashreplace")

    files = {}
    for path in dict.fromkeys([args.reference, *args.locales]):
        try:
            files[path] = load(path)
        except (OSError, ValueError) as error:
            parser.error(f"can't read {path}: {error}")

    reference = files[args.reference][0]
    total = 0
    for path, (messages, duplicates) in files.items():
        errors, warnings = [f"DUPLICATE {key}" for key in duplicates], []
        if path == args.reference:
            errors += collect(messages, args.style)[1]
        else:
            found, warnings = check(reference, messages, args.style)
            errors += found
        for line in errors + warnings:
            print(f"{path}: {line}")
        total += len(errors)
    print(f"{'FAIL' if total else 'PASS'}: {total} problem(s) in {len(files)} file(s)")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
