# Changelog

## 0.2.0 (2026-11-27)
- slop-audit always checks the AI disclosure and reports a missing or inaccurate one as a top finding.
- Cited Steam-review figures are labeled as a secondary, unverified source and used as a ranking, not exact rates.
- Removed the `/slop-audit` and `/perf-pass` commands that duplicated the skills of the same name (call the skills
  directly: `/handcrafted:slop-audit`, `/handcrafted:perf-pass`). `/disclosure` stays.
- Text linter: `--allow` / `.handcrafted-allow` for words the game uses on purpose (e.g. "delve" in a dungeon game),
  `--warn` to report without failing CI, and a reminder that no hits doesn't mean "not AI".

## 0.1.0 (2026-11-27)
- First version: 9 skills, the skeptical-reviewer agent, 3 commands, text linter.
