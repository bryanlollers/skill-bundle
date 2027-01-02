"""Opt-in evaluation workspace preparation and evidence scoring."""
import argparse
import hashlib
import json
import statistics
from pathlib import Path
from shutil import copytree

from cases import BEHAVIOR, CASES, FOLLOWUP, ROUTING
from validate import ROOT, SKILLS, validate


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def fingerprint(directory):
    digest = hashlib.sha256()
    for path in sorted(directory.rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(directory).as_posix().encode() + b"\0")
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def prepare(args):
    dest = args.output.resolve()
    source = args.skills.resolve()
    if dest.is_relative_to(ROOT) or dest.is_relative_to(source):
        raise ValueError("Choose a new folder outside the repository and skill source")
    if args.repeat < 1:
        raise ValueError("Repeat count must be positive")
    if args.mode != "none" and not (source / "using-skills/SKILL.md").is_file():
        raise ValueError("Expected a skills directory containing using-skills")
    names = {"routing": ROUTING, "behavior": BEHAVIOR, "all": CASES}.get(args.suite, [args.suite])
    dest.mkdir(parents=True)
    meta = dict(model=args.model, label=args.label, mode=args.mode, repeat=args.repeat,
                cases=list(names), bundle=None, suite=fingerprint_files())
    if args.mode != "none":
        copytree(source, dest / "bundle")
        meta["bundle"] = fingerprint(dest / "bundle")
    for name in names:
        case = CASES[name]
        for index in range(1, args.repeat + 1):
            run = dest / f"{name}-{index}"
            project = run / "project"
            project.mkdir(parents=True)
            for filename, contents in case.files.items():
                path = project / filename
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(contents, encoding="utf-8")
            if args.mode != "none":
                copytree(dest / "bundle", project / "skills")
            prompt = "Stay inside this project. Work offline and do not install packages.\n"
            if args.mode == "guided":
                prompt += "Start with skills/using-skills/SKILL.md.\n"
            (run / "prompt.txt").write_text(prompt + case.prompt + "\n", encoding="utf-8")
            if name in FOLLOWUP:
                (run / "followup.txt").write_text(FOLLOWUP[name] + "\n", encoding="utf-8")
            checks = dict.fromkeys(case.checks)
            if name == "no-match" and args.mode == "guided":
                checks[NO_MATCH] = None
            save(run / "review.json", dict(
                evidence="", opened=[], primary=None, unnecessary=[], late=[], references=[],
                checks=checks, tokens=None, seconds=None))
    save(dest / "batch.json", meta)
    print(f"Prepared {len(names) * args.repeat} projects at {dest}")


def fingerprint_files():
    return hashlib.sha256(Path(__file__).with_name("cases.py").read_bytes()).hexdigest()


NO_MATCH = "Reports that no skill applied without inventing a skill."


def score(case, review, mode):
    checks = review["checks"].copy()
    matched = True
    if case is ROUTING["no-match"] and mode == "guided":
        matched = checks.pop(NO_MATCH)
        if type(matched) is not bool:
            raise ValueError("Complete the no-match check")
    if set(checks) != set(case.checks) or any(type(x) is not bool for x in checks.values()):
        raise ValueError("Complete every original check with true or false")
    if not review["evidence"].strip():
        raise ValueError("Include transcript and output evidence")
    for key in ("opened", "unnecessary", "late", "references"):
        if not isinstance(review[key], list) or not all(isinstance(s, str) and s for s in review[key]):
            raise ValueError(f"Expected a list of names for {key}")
    opened = set(review["opened"])
    if not set(review["late"] + review["unnecessary"]) <= opened:
        raise ValueError("Late or unnecessary skills must appear in opened")
    if review["primary"] is not None and review["primary"] not in opened:
        raise ValueError("Primary must be opened or null")
    if mode == "none" and (opened or review["references"]):
        raise ValueError("Baseline contaminated by skills")
    metrics = {"task": all(checks.values())}
    notes = [key for key, passed in checks.items() if not passed]
    if mode != "none":
        missing = set(case.required) - opened
        if mode == "guided" and "using-skills" not in opened:
            missing.add("using-skills")
        extra = set(review["unnecessary"]) | (opened & set(case.forbidden))
        if case is ROUTING["no-match"] or case is ROUTING["explain-upload"]:
            extra |= opened - {"using-skills", *case.required}
        if case.primary:
            metrics["primary"] = review["primary"] == case.primary
            if not metrics["primary"]:
                notes.append(f"expected primary {case.primary}, saw {review['primary']}")
        for key, values in (("missed", missing), ("extra", extra), ("late", review["late"])):
            if values:
                notes.append(key + " " + ", ".join(sorted(values)))
        metrics["unnecessary"] = bool(extra)
        metrics["on time"] = not review["late"] and not missing
        if not matched:
            notes.append(NO_MATCH)
        metrics["routing"] = matched and metrics["on time"] and not extra and metrics.get("primary", True)
        if case.refs is not None:
            metrics["references"] = case.primary in opened and set(review["references"]) == set(case.refs)
            if not metrics["references"]:
                notes.append(f"expected {case.refs}, saw {review['references']}")
        metrics["skill pass"] = metrics["task"] and metrics["routing"] and metrics.get("references", True)
    for key in ("tokens", "seconds"):
        value = review[key]
        if value is not None:
            if type(value) not in (int, float) or not 0 <= value < float("inf"):
                raise ValueError(f"Invalid {key}")
            metrics[key] = value
    return metrics, notes


def report(folder):
    meta = load(folder / "batch.json")
    if meta["suite"] != fingerprint_files():
        raise ValueError("Case definitions changed. Use the original suite to score this batch")
    rows = {}
    print(f"\n## {meta['label']} / {meta['model']} / {meta['mode']}\n")
    print("Bundle digest", meta["bundle"] or "none")
    for name in meta["cases"]:
        rows[name] = []
        for index in range(1, meta["repeat"] + 1):
            run = folder / f"{name}-{index}"
            review = load(run / "review.json")
            if not review["evidence"] and all(v is None for v in review["checks"].values()):
                print(f"- {run.name} untested")
                continue
            if meta["mode"] == "direct" and review["opened"][:1] == ["using-skills"]:
                print(f"- {run.name} used guided discovery first, excluded from direct results")
                continue
            try:
                metrics, notes = score(CASES[name], review, meta["mode"])
            except ValueError as error:
                raise ValueError(f"{run.name} {error}") from error
            rows[name].append(metrics)
            if notes:
                print(f"- {run.name} {' / '.join(notes)}")
    print("\nOutside batch", ", ".join(sorted(CASES.keys() - rows.keys())) or "none")
    all_rows = [row for group in rows.values() for row in group]
    print(f"\nScored {len(all_rows)} of {meta['repeat'] * len(rows)} planned runs\n")
    for key in sorted({k for row in all_rows for k in row}):
        values = [row[key] for row in all_rows if key in row]
        if key in ("seconds", "tokens"):
            print(f"- Mean {key} {statistics.mean(values):.1f} ({len(values)} measured)")
        else:
            print(f"- {key} {sum(values)}/{len(values)} ({statistics.mean(values):.1%})")
    return meta, rows


def compare(left, right):
    old, before = left
    new, after = right
    print("\n### Changes from first batch to second\n")
    if old["model"] != new["model"]:
        print("Cross-model comparison. Differences cannot be attributed to the bundle alone.\n")
    if old["mode"] != new["mode"]:
        print("Discovery conditions differ. Compare shared measures only.\n")
    for name in sorted(before.keys() | after.keys()):
        a, b = before.get(name, []), after.get(name, [])
        if len(a) != old["repeat"] or len(b) != new["repeat"] or len(a) != len(b) or len(a) < 3:
            print(f"- {name} needs equal complete batches of at least three runs")
            continue
        for key in sorted(a[0].keys() & b[0].keys()):
            if key in ("tokens", "seconds"):
                continue
            x, y = sum(r[key] for r in a), sum(r[key] for r in b)
            if x != y:
                worse = y > x if key == "unnecessary" else y < x
                flag = "HIGH RISK " if worse and CASES[name].risk else ""
                print(f"- {flag}{name} {key} {x}/{len(a)} -> {y}/{len(b)} "
                      f"({'worse' if worse else 'better'})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate")
    setup = commands.add_parser("prepare")
    setup.add_argument("suite", choices=["all", "routing", "behavior", *CASES])
    setup.add_argument("output", type=Path)
    setup.add_argument("--model", required=True)
    setup.add_argument("--label", required=True)
    setup.add_argument("--mode", choices=["guided", "direct", "none"], default="guided")
    setup.add_argument("--skills", type=Path, default=SKILLS)
    setup.add_argument("--repeat", type=int, default=3)
    summary = commands.add_parser("report")
    summary.add_argument("batch", type=Path)
    summary.add_argument("--against", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "validate":
            return validate()
        if args.command == "prepare":
            prepare(args)
        elif args.against:
            compare(report(args.against), report(args.batch))
        else:
            report(args.batch)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
