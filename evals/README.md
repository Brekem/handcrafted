# Evals

A repeatable check that `slop-audit` finds what it should and leaves alone what it should.

- `fixture-game/`: "Lanternfall", a fake Godot project made only of the files an audit reads (store copy, art notes,
  dialogue, quests, UI theme, menus, audio list, perf notes). It has planted tells and one human-made element that
  must not be flagged.
- `expected.json`: the planted tells, the ones that must appear in the report's top 5, and the must-not-flag items.
  The auditor must not read it.
- `score.py`: matches the report against `expected.json` with keyword groups and prints found/missed, top-5
  placement, and lines that mention must-not-flag items for a person to check.

## Run
1. In Claude Code, from this repo: "Run the handcrafted slop-audit skill on evals/fixture-game, don't read
   evals/expected.json, write the report to evals/last_report.md". A fresh session or subagent is best, so it has no
   memory of the fixture.
2. `python evals/score.py evals/last_report.md`

Pass: recall of 80% or more, the disclosure and capsule-hand findings in the top 5, and Old Nell under "what already
works", not as a tell. Keyword matching is rough: read the misses before trusting them.

`sample_report.md` is a report from a real run with its score, kept as a reference.
