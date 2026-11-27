# Handcrafted

An open-source Claude Code plugin (skills, an agent and commands) that helps a game **not look, sound or read like
low-effort AI output**, and fixes the things players hate in any game: stutter, unskippable content, broken options.

It is like a front-end design skill, but for games: art direction, UI, writing, audio, performance, player respect,
store page, and honest AI disclosure.

> Handcrafted does **not** help hide AI use or evade store disclosure rules. The goal is a game made with care and
> disclosed honestly. Players punish hidden AI harder than disclosed AI.

## Why
Research on Steam reviews that mention AI shows players punish it most in the store page, cutscenes and in-game art,
then voice, writing and music; once they spot one tell, trust collapses and they hunt for more. See
`skills/slop-audit/references/tells.md` for the catalog and sources.

## What's inside

| Skill | What it does |
|-------|--------------|
| `slop-audit` | Ranked audit of AI tells, generic defaults and player-hostile design |
| `art-direction` | Style bible, kill the default-engine look, unify mixed assets, lighting |
| `game-ui-craft` | UI that belongs to the world: type, hierarchy, HUD, options menu |
| `writing-voice` | Character voice sheets, quest stakes, and a linter for LLM phrasing (EN/ES) |
| `audio-voice` | Voice, music motifs and layered SFX that don't sound generated |
| `perf-pass` | Budget, repeatable benchmark, stutter fixes (Unreal, Godot, Unity notes) |
| `respect-player` | Skippable content, options, accessibility, saves, fairness |
| `ai-disclosure` | AI-use inventory and honest store disclosure (Steam pre/live-generated) |
| `store-page` | Capsule, screenshots, trailer and copy that show the real game |

Agent: `skeptical-reviewer`, a fresh-eyes pass as a skeptical Steam reviewer.

Command: `/disclosure`. Every skill can also be called directly, e.g. `/handcrafted:slop-audit` or `/handcrafted:perf-pass 60 fps 1080p`.

## Install (Claude Code)

```
/plugin marketplace add Brekem/handcrafted
/plugin install handcrafted@handcrafted
```

The skills are plain `SKILL.md` files, so other agents that read that format (Codex, Cursor and others) can use the
`skills/` folder directly.

## Text linter
`skills/writing-voice/scripts/lint_text.py` needs only Python 3:

```
python skills/writing-voice/scripts/lint_text.py path/to/game
```

Use `--list my-terms.md` to swap in your own term list.

It prints `file:line: [term] text` and exits with 1 if it finds anything, so it can run in CI.

## Status
v0.1: first version, not yet tested on many projects. Feedback and contributions welcome; see `CONTRIBUTING.md`.

## License
MIT
