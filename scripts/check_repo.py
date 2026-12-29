#!/usr/bin/env python3
"""Self-check for this marketplace repo. Read-only, stdlib only.

Usage: python3 -I scripts/check_repo.py [repo-root]
Exit 0 = clean or warnings only, 1 = at least one fail.

Checks: SKILL.md frontmatter (present, name == directory, kebab-case, lengths,
values a strict YAML parser would reject), equal versions across a plugin's
manifests and the marketplace entry, relative Markdown links under plugins/,
the CONTEXT.md skill index, and a changelog entry for uncommitted changes.

When Python cannot run, do the same by hand:
plugins/dna/references/manual-checks.md
"""
import json
import re
import subprocess
import sys
from pathlib import Path

NAME_MAX, DESC_MAX = 64, 1024
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^(```|~~~)")
items = []


def fail(path, msg):
    items.append(("FAIL", str(path), msg))


def warn(path, msg):
    items.append(("WARN", str(path), msg))


def frontmatter(text):
    """Return {key: raw value} for top-level scalar keys, or None if there is no block."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return out
        m = re.match(r"^([A-Za-z_][\w-]*):[ \t]*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).rstrip()
    return None


def scalar(raw, path, key):
    """Unquote a one-line YAML scalar; flag what a strict parser would reject."""
    if raw[:1] in ("'", '"'):
        q = raw[0]
        if len(raw) < 2 or raw[-1] != q:
            fail(path, f"{key}: unterminated {q} quote")
            return raw
        body = raw[1:-1]
        if q == "'":
            if re.search(r"(?<!')'(?!')", body.replace("''", "")):
                fail(path, f"{key}: single quote inside a single-quoted value must be doubled")
            return body.replace("''", "'")
        return body
    if raw[:1] in ("|", ">"):
        warn(path, f"{key}: block scalar; not length-checked")
        return ""
    if ": " in raw or raw.endswith(":"):
        fail(path, f"{key}: unquoted value contains ': ' (invalid in strict YAML); wrap it in quotes")
    if " #" in raw:
        fail(path, f"{key}: unquoted value contains ' #' (read as a comment); wrap it in quotes")
    if raw[:1] in "[{&*!%@`":
        fail(path, f"{key}: unquoted value starts with a YAML indicator; wrap it in quotes")
    return raw


def check_skills(root):
    found = {}
    for plugin in sorted((root / "plugins").glob("*")):
        for d in sorted((plugin / "skills").glob("*")):
            if not d.is_dir():
                continue
            rel = d.relative_to(root)
            found[f"{plugin.name}:{d.name}"] = rel
            f = d / "SKILL.md"
            if not f.is_file():
                fail(rel, "no SKILL.md")
                continue
            fm = frontmatter(f.read_text(encoding="utf-8", errors="replace"))
            if fm is None:
                fail(f.relative_to(root), "no frontmatter block")
                continue
            for key, limit in (("name", NAME_MAX), ("description", DESC_MAX)):
                if key not in fm or not fm[key]:
                    fail(f.relative_to(root), f"frontmatter lacks {key}")
                    continue
                val = scalar(fm[key], f.relative_to(root), key)
                if len(val) > limit:
                    fail(f.relative_to(root), f"{key} is {len(val)} characters, limit {limit}")
                if key == "name":
                    if val != d.name:
                        fail(f.relative_to(root), f"name '{val}' differs from directory '{d.name}'")
                    if not KEBAB.match(val):
                        fail(f.relative_to(root), f"name '{val}' is not kebab-case")
    return found


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        fail(path, f"unreadable JSON: {e}")
        return {}


def check_versions(root):
    market = root / ".claude-plugin" / "marketplace.json"
    listed = {p.get("name"): p for p in load(market).get("plugins", [])} if market.is_file() else {}
    for plugin in sorted((root / "plugins").glob("*")):
        seen = {}
        for m in sorted(plugin.glob(".*-plugin/plugin.json")) + sorted(plugin.glob("gemini-extension.json")):
            data = load(m)
            seen[str(m.relative_to(root))] = data.get("version")
            if data.get("name") != plugin.name:
                fail(m.relative_to(root), f"name '{data.get('name')}' differs from directory '{plugin.name}'")
        if plugin.name in listed:
            seen[".claude-plugin/marketplace.json"] = listed[plugin.name].get("version")
        else:
            fail(".claude-plugin/marketplace.json", f"plugin '{plugin.name}' is not listed")
        if len(set(seen.values())) > 1:
            fail(plugin.relative_to(root), "versions differ: " + ", ".join(f"{k}={v}" for k, v in seen.items()))


def check_links(root):
    for f in sorted((root / "plugins").rglob("*.md")):
        fenced = False
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if FENCE.match(line.strip()):
                fenced = not fenced
                continue
            if fenced:
                continue
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#") or "<" in target:
                    continue
                path = target.split("#")[0]
                if path and not (f.parent / path).exists():
                    fail(f"{f.relative_to(root)}:{n}", f"link target does not exist: {target}")


def check_index(root, found):
    ctx = root / "CONTEXT.md"
    if not ctx.is_file():
        fail("CONTEXT.md", "missing")
        return
    rows = set(re.findall(r"^\|\s*`([a-z0-9-]+:[a-z0-9-]+)`", ctx.read_text(encoding="utf-8"), re.M))
    for key in sorted(set(found) - rows):
        fail("CONTEXT.md", f"skill {key} has no row in the skill index")
    for key in sorted(rows - set(found)):
        fail("CONTEXT.md", f"index row {key} has no skill directory")


def check_changelog(root):
    try:
        out = subprocess.run(["git", "-C", str(root), "status", "--porcelain"],
                             capture_output=True, text=True, timeout=10).stdout
    except Exception:
        return
    changed = [line[3:] for line in out.splitlines()]
    if changed and "CHANGELOG.md" not in changed:
        warn("CHANGELOG.md", f"{len(changed)} uncommitted path(s) and no changelog change")


def main(argv):
    root = Path(argv[0] if argv else Path(__file__).resolve().parent.parent).resolve()
    if not (root / "plugins").is_dir():
        print(__doc__)
        return 2
    found = check_skills(root)
    check_versions(root)
    check_links(root)
    check_index(root, found)
    check_changelog(root)
    for kind, path, msg in items:
        print(f"{kind:5} {path}: {msg}")
    failed = any(k == "FAIL" for k, _, _ in items)
    print(f"{len(found)} skills checked")
    print("FAIL" if failed else "OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
