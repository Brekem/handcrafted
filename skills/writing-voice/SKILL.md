---
name: writing-voice
description: Find and rewrite dialogue, quest text, item descriptions, store copy and UI strings that read as LLM-written or generic, and give the game and each character a distinct voice. Use when reviewing or writing any player-facing text, localization, NPC dialogue or quest design; when text "sounds like ChatGPT" or every character sounds the same.
---

# Writing voice

Dialogue and quests are where players are most hostile to AI (83% and 77% negative in a 1.75M-player survey). The tell
is not bad grammar; it is smooth, polite, interchangeable text.

## 1. Lint the text

Run `scripts/lint_text.py <folder-or-file>` (Python 3, no dependencies). It scans text, JSON, CSV, PO, INI, YAML and
source string literals for LLM vocabulary and structures listed in `references/llm-tells.md` and prints each hit with
file and line. If Python is not available, read the files and apply the same list by hand.

A hit is not automatically wrong; it is a line to look at. Rewrite the ones a person from the setting would not say.

## 2. Give every speaker a voice

For each recurring character, write three lines in a `voice sheet`:
- What they want, what they hide, how they talk (length, slang, dialect, rhythm, what they never say).
- One line only they could say.

Then reread their dialogue against the sheet. If you can swap two characters' lines without anyone noticing, rewrite.
Local dialect, swearing, interruptions, wrong guesses and jokes are signs of a person.

## 3. Fix quests, not just words

- Every quest needs a person who wants it and a cost for failing. "Bring 10 X" becomes "Doña Carmen's son owes money
  to the wrong people; the collector comes Friday".
- Vary the verbs: follow, overhear, lie, choose, protect, steal. Not only fetch and kill.
- Let the world react: the NPC remembers, prices change, someone else knows.

## 4. Store and UI copy

Short, concrete, in the game's voice. Lead with what the player does. Ban: "embark", "immerse yourself", "unforgettable
journey", "rich tapestry", "like never before".

## Rules
- Keep human-written text human: do not "polish" it into blandness.
- If generated text ships, it is disclosed (see `ai-disclosure`), and edited by a person for voice.
- Localize with native speakers of the target region; regional voice matters more than literal accuracy.
