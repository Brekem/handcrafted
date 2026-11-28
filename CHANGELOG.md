# Changelog

## 0.3.1 (2026-11-28)
- Text linter: 25 more Spanish marketing and LLM phrases ("embárcate", "experiencia única", "no es solo un X, es"...),
  with a test.
- CI uses actions/checkout v5 and setup-python v6 (Node 24).

## 0.3.0 (2026-11-28)
- Removed the per-area Steam figures (92/78/66/61/57/49%): the cited page does not contain them. Areas are now
  weighted 1-5 by an explicit heuristic (how early and how long players look), and the one verifiable study
  (Bazzaz & Cooper 2026, 508,192 reviews: AI read as low developer investment) is cited instead. Also dropped the
  survey figures in writing-voice that could not be checked.
- skeptical-reviewer: calibration section with what is NOT a tell and weak vs strong examples.
- `tools/validate_plugin.py` checks manifests, frontmatter, skill names and referenced files; unit tests for it and
  the text linter in `tests/`; GitHub Actions runs both.
- Text linter ignores intro text above the first section of the term list.
- `evals/`: a fake game with 17 planted tells, one must-not-flag human element, and `score.py`. First run: 17/17
  found, both must-lead findings in the top 5, the human element listed under what works. The fixture states its
  tells plainly (art is described in notes), so this is an easy floor, not proof on real games.
- Full Spanish README; README explains the linter options and how to test the plugin.
- perf-pass: frame pacing, loading and check sections for Godot and Unity.

## 0.2.0 (2026-11-27)
- slop-audit always checks the AI disclosure and reports a missing or inaccurate one as a top finding.
- Cited Steam-review figures are labeled as a secondary, unverified source and used as a ranking, not exact rates.
- Removed the `/slop-audit` and `/perf-pass` commands that duplicated the skills of the same name (call the skills
  directly: `/handcrafted:slop-audit`, `/handcrafted:perf-pass`). `/disclosure` stays.
- Text linter: `--allow` / `.handcrafted-allow` for words the game uses on purpose (e.g. "delve" in a dungeon game),
  `--warn` to report without failing CI, and a reminder that no hits doesn't mean "not AI".

## 0.1.0 (2026-11-27)
- First version: 9 skills, the skeptical-reviewer agent, 3 commands, text linter.
