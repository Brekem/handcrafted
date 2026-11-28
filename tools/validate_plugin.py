#!/usr/bin/env python3
"""Check the Handcrafted plugin's structure. No dependencies.

Usage: python3 tools/validate_plugin.py [plugin-root]

Checks: manifests parse and agree; every skill, agent and command has frontmatter with the fields Claude Code needs;
skill names match their folders; files a skill points to in backticks exist; the plugin version has a CHANGELOG
entry. Exit code 1 on any error.
"""
import json
import os
import re
import sys

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Backticked relative paths like `references/tells.md` or `slop-audit/references/tells.md`
PATH_RE = re.compile(r"`((?:[\w.-]+/)+[\w.-]+\.(?:md|py|txt|json))`")


def frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, text[end + 4:]


def validate(root):
    errors = []

    def err(msg):
        errors.append(msg)

    def load(rel):
        try:
            with open(os.path.join(root, rel), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError) as e:
            err(f"{rel}: {e}")
            return {}

    plugin = load(".claude-plugin/plugin.json")
    market = load(".claude-plugin/marketplace.json")
    name = plugin.get("name", "")
    if not NAME_RE.match(name):
        err(f"plugin.json: name {name!r} must be kebab-case")
    version = plugin.get("version", "")
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        err(f"plugin.json: version {version!r} must be x.y.z")
    if not plugin.get("description"):
        err("plugin.json: missing description")
    entries = market.get("plugins", [])
    if not any(p.get("name") == name for p in entries):
        err(f"marketplace.json: no plugin entry named {name!r}")
    for p in entries:
        src = p.get("source")
        if isinstance(src, str) and not os.path.isdir(os.path.join(root, src)):
            err(f"marketplace.json: source {src!r} is not a folder")

    skills_dir = os.path.join(root, "skills")
    skill_names = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d))) \
        if os.path.isdir(skills_dir) else []
    if not skill_names:
        err("skills/: no skills found")
    for skill in skill_names:
        rel = f"skills/{skill}/SKILL.md"
        path = os.path.join(root, rel)
        if not os.path.isfile(path):
            err(f"{rel}: missing")
            continue
        fields, body = frontmatter(path)
        if fields is None:
            err(f"{rel}: no frontmatter")
            continue
        if fields.get("name") != skill:
            err(f"{rel}: name {fields.get('name')!r} must match folder {skill!r}")
        desc = fields.get("description", "")
        if len(desc) < 40:
            err(f"{rel}: description too short to trigger reliably")
        if len(desc) > 1024:
            err(f"{rel}: description over 1024 characters")
        for ref in PATH_RE.findall(body):
            first = ref.split("/")[0]
            if first not in ("references", "templates", "scripts") and first not in skill_names:
                continue   # a path in the user's game project, not in this plugin
            here = os.path.join(root, "skills", skill, ref)
            other = os.path.join(root, "skills", ref)
            top = os.path.join(root, ref)
            if not (os.path.exists(here) or os.path.exists(other) or os.path.exists(top)):
                err(f"{rel}: points to `{ref}`, which does not exist")

    for kind, required in (("agents", ("name", "description")), ("commands", ("description",))):
        folder = os.path.join(root, kind)
        if not os.path.isdir(folder):
            continue
        for fname in sorted(os.listdir(folder)):
            if not fname.endswith(".md"):
                continue
            rel = f"{kind}/{fname}"
            fields, _ = frontmatter(os.path.join(folder, fname))
            if fields is None:
                err(f"{rel}: no frontmatter")
                continue
            for key in required:
                if not fields.get(key):
                    err(f"{rel}: missing {key}")
            if kind == "agents" and fields.get("name") != fname[:-3]:
                err(f"{rel}: name {fields.get('name')!r} must match file name")
            if kind == "commands" and fname[:-3] in skill_names:
                err(f"{rel}: duplicates the skill of the same name")

    changelog = os.path.join(root, "CHANGELOG.md")
    if os.path.isfile(changelog):
        with open(changelog, encoding="utf-8") as f:
            if f"## {version}" not in f.read():
                err(f"CHANGELOG.md: no entry for {version}")
    else:
        err("CHANGELOG.md: missing")
    return errors


def main(argv):
    root = argv[0] if argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    errors = validate(root)
    for e in errors:
        print(f"error: {e}")
    print(f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
