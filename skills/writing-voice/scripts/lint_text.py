#!/usr/bin/env python3
"""Flag LLM-sounding phrases in a game's player-facing text.

Usage: python3 lint_text.py <file-or-folder> [more paths...] [--list terms.md] [--allow words.txt] [--warn]
  --allow  words this game uses on purpose (default: .handcrafted-allow in the first folder)
  --warn   always exit 0 (report only, for CI)

Reads words and regex patterns from llm-tells.md (all sections; lines under a heading are terms) and prints
"path:line: [term] text". Exit code 1 if anything was found. No dependencies.
"""
import os
import re
import sys

TEXT_EXT = {".txt", ".json", ".csv", ".po", ".ini", ".yaml", ".yml", ".md", ".xml", ".cfg", ".lua", ".gd",
            ".cs", ".cpp", ".h", ".hpp", ".py", ".js", ".ts", ".tres", ".tscn"}
SKIP_DIRS = {".git", "node_modules", "Binaries", "Intermediate", "Saved", "DerivedDataCache", ".godot", "Library",
             "Temp", "obj", "bin", "Packaged"}
STRING_EXT = {".cs", ".cpp", ".h", ".hpp", ".py", ".js", ".ts", ".lua", ".gd"}   # only check string literals
STRING_RE = re.compile(r'"((?:[^"\\]|\\.){4,})"')


def load_terms(path):
    terms = []
    in_section = False   # text before the first "## " heading is an intro, not terms
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if line.startswith("## "):
                in_section = True
                continue
            if not line or line.startswith("#") or not in_section:
                continue
            is_regex = any(ch in line for ch in "\\()[]{}?.*+|") or line == "—"
            try:
                rx = re.compile(line if is_regex else r"(?<!\w)" + re.escape(line) + r"(?!\w)", re.IGNORECASE)
            except re.error:
                continue
            terms.append((line, rx))
    return terms


def candidates(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in files:
                if os.path.splitext(name)[1].lower() in TEXT_EXT:
                    yield os.path.join(root, name)


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    list_path = os.path.join(here, "..", "references", "llm-tells.md")
    allow_path = None
    warn_only = False
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--list" and i + 1 < len(argv):
            list_path = argv[i + 1]
            i += 2
            continue
        if argv[i] == "--allow" and i + 1 < len(argv):
            allow_path = argv[i + 1]
            i += 2
            continue
        if argv[i] == "--warn":
            warn_only = True
            i += 1
            continue
        args.append(argv[i])
        i += 1
    if not args:
        print(__doc__)
        return 2
    # Words that belong to this game (e.g. "delve" in a dungeon game): one per line in .handcrafted-allow at the
    # first path given, or in the file passed with --allow.
    if allow_path is None:
        first = args[0] if os.path.isdir(args[0]) else os.path.dirname(os.path.abspath(args[0]))
        candidate = os.path.join(first, ".handcrafted-allow")
        allow_path = candidate if os.path.exists(candidate) else None
    allowed = set()
    if allow_path:
        with open(allow_path, encoding="utf-8") as f:
            allowed = {l.strip().lower() for l in f if l.strip() and not l.startswith("#")}
    terms = [(t, rx) for t, rx in load_terms(list_path) if t.lower() not in allowed]
    hits = 0
    for path in candidates(args):
        ext = os.path.splitext(path)[1].lower()
        try:
            with open(path, encoding="utf-8", errors="replace") as f:
                lines = f.readlines()
        except OSError:
            continue
        for n, line in enumerate(lines, 1):
            chunks = [m.group(1) for m in STRING_RE.finditer(line)] if ext in STRING_EXT else [line]
            for chunk in chunks:
                for term, rx in terms:
                    if rx.search(chunk):
                        hits += 1
                        print(f"{path}:{n}: [{term}] {chunk.strip()[:160]}")
    print(f"\n{hits} hit(s). Each is a line to reread in a character's voice, not an automatic error.")
    print("No hits does not mean the text isn't AI-written; this only catches common phrasing habits.")
    return 1 if hits and not warn_only else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
