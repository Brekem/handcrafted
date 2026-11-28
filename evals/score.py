#!/usr/bin/env python3
"""Score a slop-audit report against expected.json.

Usage: python3 evals/score.py <report.md> [expected.json]
Prints found/missed per planted tell, checks top-5 placement for the ones that must lead, and lists lines that
mention a must-not-flag item so a person can check them. Exit 1 if recall < 80% or a top-5 item is missing there.
"""
import json
import os
import re
import sys


def section(text, start_pat, stop_pat=r"^## "):
    m = re.search(start_pat, text, re.I | re.M)
    if not m:
        return ""
    rest = text[m.end():]
    s = re.search(stop_pat, rest, re.M)
    return rest[: s.start()] if s else rest


def matches(item, text):
    t = text.lower()
    if not any(k in t for k in item["any"]):
        return False
    return all(re.search(group, t) for group in item.get("all", []))


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    report = open(argv[0], encoding="utf-8").read()
    exp_path = argv[1] if len(argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "expected.json")
    exp = json.load(open(exp_path, encoding="utf-8"))
    top5 = section(report, r"^## Top 5")
    works = section(report, r"^## What already works")
    found = 0
    bad_top = []
    for item in exp["must_find"]:
        ok = matches(item, report)
        found += ok
        mark = "found " if ok else "MISSED"
        extra = ""
        if item.get("top5"):
            in_top = matches(item, top5)
            extra = " (in top 5)" if in_top else " (NOT in top 5)"
            if not in_top:
                bad_top.append(item["id"])
        print(f"{mark} {item['id']}{extra}")
    total = len(exp["must_find"])
    recall = found / total
    print(f"\nRecall: {found}/{total} = {recall:.0%}")
    for item in exp.get("must_not_flag", []):
        lines = [l.strip() for l in report.splitlines() if any(k in l.lower() for k in item["terms"])]
        in_works = any(k in works.lower() for k in item["terms"])
        print(f"\nCheck by hand, {item['id']} ({item['note']}); listed under what works: {in_works}")
        for l in lines:
            print(f"  > {l[:150]}")
    return 0 if recall >= 0.8 and not bad_top else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
