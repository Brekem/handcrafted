# Changelog

## 0.4.1 (2026-12-02)
The owner's decision on the 1% low ("even first"), same wording as AAA's `performance` and `aaa-audit`:
- `perf-pass`: the target is met when the 1% low reaches it and stays within 20% of the average; only then is the
  leftover a visual budget, spent step by step and stopped before either condition breaks (was "until the 1% low
  sits just above the target", which could leave lows far below the average).

## 0.4.0 (2026-12-02)
The owner's decisions on where the three plugins (handcrafted, AAA, pensamiento-critico) contradicted each other:
- `slop-audit`: fixes start on the top item without waiting for another round (was "offer to fix"); things that cost
  money, downloads or accounts still need the owner's OK. If an `aaa-audit` ran too, the two scales stay separate.
- `perf-pass`: batch changes and measure once; one thing at a time only to isolate a cause (matches `razonable`).
- Not changed yet: the "1% low just above the target" rule vs AAA's "within 20% of the average"; the owner hasn't
  decided.
- Kept on purpose: `respect-player` and `perf-pass` overlap with AAA's `ux-accessibility` and `performance`, so each
  plugin works alone.

## 0.3.2 (2026-12-02)
Devil's-advocate round over all 9 skills, plus a review by the `critico` agent:
- Text linter: the em dash rule only flags a dash glued between two words ("market—alive") on a line that doesn't
  open dialogue with a dash, so Spanish dialogue ("—Hola —dijo Ana—.", "—Ya voy—dijo.", also inside JSON strings) is
  no longer flagged; test added (fails with the old rule).
- `ai-disclosure`: the unsourced "players punish hidden AI more" line is replaced by a sourced case (Indie Game Awards
  took back Clair Obscur's awards in December 2025 over undisclosed AI placeholders); the template no longer asserts
  "made by people" for areas the inventory doesn't confirm. The inventory has a "used in development, then removed?"
  column (that is the Clair Obscur case), and other stores are read, never guessed (`/disclosure itch`).
- `perf-pass` (Unreal): PSO precaching dates fixed (5.1-5.2, experimental first; on by default in recent 5.x; check
  the cvar).
- Kept as is (checked): Bazzaz & Cooper study, Steam pre/live-generated categories, Godot 4.4 and Unity notes. The
  rule-of-three pattern also catches plain item lists; kept, since hits are lines to reread, not errors.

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
