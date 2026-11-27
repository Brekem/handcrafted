---
description: Audit the game for AI tells, generic defaults and player-hostile design, ranked by how much players punish each.
argument-hint: "[path or area, e.g. store, ui, writing; empty = whole project]"
---

Use the `slop-audit` skill to audit $ARGUMENTS (the whole project if empty).

Collect evidence first (screenshots in the project, store text, dialogue and UI strings, options menu, a perf capture if
one exists). Run the writing-voice linter on text if Python is available. Then produce the ranked report from the
skill's template and offer to apply the top fixes using the matching skills. Ask before changing art or audio files.
