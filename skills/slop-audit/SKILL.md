---
name: slop-audit
description: Audit a game for the things players read as "AI-made", low-effort or disrespectful, and rank them by how hard players punish them. Use when asked to review a game, a build, screenshots, a store page or a trailer for "AI slop", generic look, or "why does this feel cheap"; before a Steam page goes live; or as the first step of any handcrafted pass. Engine-agnostic (Unreal, Godot, Unity, custom).
---

# Slop audit

You are reviewing a game the way a skeptical Steam reviewer would, then turning what you find into a ranked fix list.
The goal is a game that feels **made by people who cared**. It is not to hide AI use: anything AI-made that ships stays
disclosed (see the `ai-disclosure` skill). Never suggest ways to evade detection or a store's disclosure rules.

## What players actually punish (and how hard)

A reported analysis of Steam reviews that mention AI (secondary source, see `references/tells.md`; not independently
verified) found the share of "not recommended" reviews highest when the AI was in store/marketing images (**92%**),
then cutscenes (**78%**), in-game art (**66%**), voice (**61%**), writing (**57%**) and music (**49%**). Treat the
numbers as a ranking of where players are harshest, not as exact rates, and don't quote them to players as fact. Two
more findings drive the method:

1. **Trust collapses in a cascade.** Once players spot two or three AI tells, they assume *everything* is AI. One
   bad hand in the capsule art costs more than ten good textures earn back. Fix the most visible tells first.
2. **Process over polish.** Players often prefer rougher human work to polished generic output. Coherence and
   intent beat fidelity. "Looks like a default template" is a tell even when nothing is AI-generated.

## Method

1. **Collect evidence before judging.** Ask for, or capture yourself: the store page (capsule, screenshots, trailer),
   10+ in-game screenshots from different places and times of day, the main menu, options menu and HUD, a sample of
   dialogue/quest text, and the list of audio (voices, music). If the project is on disk, read the UI and text files
   directly. If the engine can render offscreen, use its screenshot tooling (see `perf-pass` for capture recipes).
2. **Walk the catalog** in `references/tells.md` area by area. For each tell found, note *where* (file, screen,
   timestamp), *what a player sees*, and *evidence* (the screenshot or line). Do not report a tell you cannot point at.
3. **Score** each finding: `severity = area weight x visibility x confidence`.
   - Area weight from the table above (store 92 ... music 49; performance and player-respect issues count as 80:
     they draw negative reviews with or without AI).
   - Visibility: 3 = first 5 minutes or store page, 2 = common in play, 1 = rare corner.
   - Confidence: 1.0 seen clearly, 0.6 likely, 0.3 hunch (say so).
4. **Report** with the template below. Lead with the five highest. For each, name the skill that fixes it
   (`art-direction`, `game-ui-craft`, `writing-voice`, `audio-voice`, `perf-pass`, `respect-player`, `store-page`,
   `ai-disclosure`).
5. **Always check the AI disclosure**, even if nobody asked: does the project use generative AI in anything players
   see or hear, and does the store text say so accurately? Report a missing or inaccurate disclosure as a top finding
   and point to `ai-disclosure`. Polishing AI content so it passes as hand-made without disclosing it is exactly what
   this plugin refuses to help with.
6. **Offer to fix**, starting with the top item. Re-capture the same evidence after each fix and show before/after.

## Report template

```
# Handcrafted audit: <game>, <date>
Evidence: <what you looked at>
Verdict in one line: <does it read as cared-for, generic, or AI-made, and why>

| # | Area | What a player sees | Where | Severity | Fix with |
|---|------|--------------------|-------|----------|----------|

## Top 5, in order
1. ... (evidence, why it hurts, the concrete fix)

## What already works (keep it)
## Disclosure status (what is AI-made and whether the store says so)
## Not checked (and why)
```

## Rules

- Be specific: "the shop sign at the market uses a different art style from every other sign", not "art is
  inconsistent".
- Separate *AI tells* from *generic tells* (default engine look, asset-pack sameness, template UI). Both hurt; the
  fixes differ.
- False accusations hurt real artists. Mark confidence honestly and never claim an asset *is* AI-made from looks alone.
- Do not recommend replacing disclosed AI content with undisclosed AI content. Recommend human work, a deliberate
  stylization, or cutting the asset.
