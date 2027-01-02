"""Structural checks for the bundle's Markdown conventions."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def check_skill(folder):
    name = folder.name
    if not re.fullmatch(SLUG, name) or not folder.is_dir() or folder.is_symlink():
        yield "expected a kebab-case skill directory"
        return
    core = folder / "SKILL.md"
    for entry in folder.iterdir():
        if entry.is_symlink() or entry.name not in {"SKILL.md", "references"}:
            yield f"unexpected entry {entry.name}"
    if not core.is_file():
        yield "missing SKILL.md"
        return
    text = read(core)
    header = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not header:
        yield "missing frontmatter"
        return
    fields = header[1].splitlines()
    if len(fields) != 2 or f"name: {name}" not in fields:
        yield "expected only name matching folder and description"
    desc = re.search(r'^description: "([^"\n]+)"$', header[1], re.M)
    if not desc or len(desc[1]) > 1024 or not re.search(r"\S.*\. Use when .+", desc[1]):
        yield 'expected one quoted outcome followed by "Use when ..." within 1024 characters'

    body = re.sub(r"^\x60{3}.*?^\x60{3}.*?$", "", text[header.end():], flags=re.M | re.S)
    headings = re.findall(r"^(#{1,6}) +(.+)$", body, re.M)
    if not headings or [h for h, _ in headings if h == "#"] != ["#"] or headings[0][0] != "#":
        yield "expected one leading title"
    sections = [title for level, title in headings if level == "##"]
    meta = name == "using-skills"
    technique = r".+ (?:Techniques|Patterns)"
    if meta:
        if sections != ["Goal", "Why", "How to discover skills"]:
            yield "invalid discovery skill sections"
    else:
        optional = [technique, "Common Rationalizations", "Red Flags"]
        remaining = iter(optional)
        if sections[:2] != ["Goal", "Why"] or any(
            not any(re.fullmatch(pattern, title) for pattern in remaining)
            for title in sections[2:]
        ):
            yield "invalid or out-of-order sections"
    current = ""
    for level, title in headings:
        if level == "##":
            current = title
        elif len(level) >= 3 and (level != "###" or not (
            current == "How to discover skills" if meta else re.fullmatch(technique, current)
        )):
            yield f"unexpected subsection {title}"

    refs = folder / "references"
    files = set()
    if refs.exists() and not refs.is_dir():
        yield "references must be a directory"
    elif refs.is_dir():
        for ref in refs.iterdir():
            if not ref.is_file() or ref.is_symlink() or not re.fullmatch(SLUG + r"\.md", ref.name):
                yield f"invalid reference {ref.name}"
                continue
            files.add("references/" + ref.name)
            if re.search(r"\]\((?!https?://|#)[^)]+\.md(?:#.*?)?\)", read(ref)):
                yield f"local document dependency in {ref.name}"
    linked = set()
    current = ""
    for line in body.splitlines():
        if line.startswith("## "):
            current = line[3:]
        for target in re.findall(r"\]\(([^)]+)\)", line):
            if target.startswith(("https://", "http://", "#")):
                continue
            if target not in files or not re.fullmatch(technique, current):
                yield f"broken or misplaced reference {target}"
            linked.add(target)
    for missing in sorted(files - linked):
        yield f"unlinked {missing}"


def validate():
    anatomy = read(ROOT / "docs/skill-anatomy.md")
    testing = read(ROOT / "docs/skill-testing.md")
    readme = read(ROOT / "README.md")
    phases = {"using-skills": ["Meta"]}
    table = anatomy.split("## Lifecycle phases\n")[1].split("\n\nPhases are")[0]
    for phase, names in re.findall(r"^\| (\w+) \| [^|\n]+ \| ([^|\n]+) \|$", table, re.M):
        if phase != "Phase":
            for name in names.split(", "):
                phases.setdefault(name, []).append(phase)
    listed = {}
    for phase, name, path in re.findall(
        r"^\| (\w+) \| \[([^]]+)\]\(skills/([^/]+)/SKILL.md\)", readme, re.M
    ):
        listed.setdefault(name, []).append(phase if name == path else "bad link")
    folders = {p.name: p for p in SKILLS.iterdir()}
    errors = []
    routed = re.findall(
        r"^\| [^|\n]+\? \| \x60([^\x60]+)\x60 \|$", read(SKILLS / "using-skills/SKILL.md"), re.M
    )
    for name in sorted((folders.keys() | set(routed)) - {"using-skills"}):
        if name not in folders or routed.count(name) != 1:
            errors.append(f"{name}: expected one using-skills row for an existing skill")
    for name in sorted(folders.keys() | phases.keys() | listed.keys()):
        if name not in folders:
            errors.append(f"{name}: documented folder missing")
            continue
        errors.extend(f"{name}: {issue}" for issue in check_skill(folders[name]))
        if len(phases.get(name, [])) != 1 or listed.get(name) != phases.get(name):
            errors.append(f"{name}: expected one matching phase in README and anatomy")
        if name != "using-skills" and not re.search(
            r"^\| \x60" + re.escape(name) + r"\x60 \|", testing, re.M
        ):
            errors.append(f"{name}: missing scenario")
    for issue in errors:
        print(issue)
    print(f"{len(folders)} entries, {len(errors)} issues")
    return int(bool(errors))
