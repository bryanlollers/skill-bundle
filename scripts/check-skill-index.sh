#!/usr/bin/env bash
# Checks that every skill in skills/ has a row in the using-skills Skill index,
# and that every index row points to a skill that exists.
# Usage: scripts/check-skill-index.sh   (run from anywhere; exits 1 on problems)
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
skills_dir="$root/skills"
index="$skills_dir/using-skills/SKILL.md"
status=0

if [ ! -f "$index" ]; then
  echo "ERROR: index not found: $index" >&2
  exit 1
fi

# Every skill folder must appear in the index (except the meta skill itself).
for dir in "$skills_dir"/*/; do
  name="$(basename "$dir")"
  [ "$name" = "using-skills" ] && continue
  if ! grep -qF "(../$name/SKILL.md)" "$index"; then
    echo "MISSING from index: $name"
    status=1
  fi
done

# Every index entry must point to an existing skill.
for name in $(grep -oE '\(\.\./[a-z0-9-]+/SKILL\.md\)' "$index" | sed -E 's#\(\.\./([^/]+)/SKILL\.md\)#\1#'); do
  if [ ! -f "$skills_dir/$name/SKILL.md" ]; then
    echo "STALE index entry (no such skill): $name"
    status=1
  fi
done

if [ "$status" -eq 0 ]; then
  echo "OK: all skills are in the index."
fi
exit "$status"
