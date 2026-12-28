#!/usr/bin/env python3
"""Checks the contrast ratio of two colors against the WCAG 2.2 AA limits.

Usage:
    python contrast.py <foreground> <background> [--type text|large|ui]

Colors are hex: 1a2b3c, 123, or with alpha, 1a2b3c80 or 1238. A leading # is
allowed, but quote it so the shell doesn't treat it as a comment. A translucent
foreground is blended onto the background first. The background must be opaque.

Types (default: text):
    text   normal-size text, 4.5:1 (SC 1.4.3)
    large  text of at least 18pt, or 14pt bold (about 24px, or 18.66px bold),
           3:1 (SC 1.4.3)
    ui     parts of controls and graphics needed to understand them, 3:1
           (SC 1.4.11)

Exit codes: 0 passes, 1 fails the limit, 2 bad input.
Uses only the Python 3 standard library. Reads and writes no files.
"""
import argparse
import math
import re

LIMITS = {"text": 4.5, "large": 3.0, "ui": 3.0}


def parse_color(value):
    """Return (r, g, b, a), with channels 0-255 and alpha 0-1."""
    digits = value.strip().removeprefix("#")
    if not re.fullmatch(r"[0-9a-fA-F]+", digits) or len(digits) not in (3, 4, 6, 8):
        raise argparse.ArgumentTypeError(
            f"{value!r} is not a hex color such as 1a2b3c or 1a2b3c80"
        )
    if len(digits) <= 4:
        digits = "".join(d * 2 for d in digits)
    r, g, b, a = bytes.fromhex(digits.ljust(8, "f"))
    return r, g, b, a / 255


def blend(foreground, background):
    alpha = foreground[3]
    return tuple(f * alpha + b * (1 - alpha) for f, b in zip(foreground[:3], background[:3]))


def luminance(rgb):
    def linear(channel):
        c = channel / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(foreground, background):
    lighter, darker = sorted(
        (luminance(blend(foreground, background)), luminance(background[:3])), reverse=True
    )
    return (lighter + 0.05) / (darker + 0.05)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("foreground", type=parse_color)
    parser.add_argument("background", type=parse_color)
    parser.add_argument("--type", choices=LIMITS, default="text")
    args = parser.parse_args()
    if args.background[3] < 1:
        parser.error("the background must be opaque; blend it with what's behind it first")

    ratio = contrast(args.foreground, args.background)
    limit = LIMITS[args.type]
    passed = ratio >= limit
    # Round down, so a ratio just under the limit never looks like a pass.
    shown = math.floor(ratio * 100 + 1e-9) / 100
    print(f"{'PASS' if passed else 'FAIL'}: {shown:.2f}:1 ({args.type} needs {limit}:1)")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
