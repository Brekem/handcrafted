---
name: ai-disclosure
description: Inventory where generative AI touched what players see or hear, and write an honest store disclosure (Steam's pre-generated and live-generated categories) and credits. Use before publishing a store page or build, when asked "do I have to disclose", or when adding/removing AI content.
---

# Honest AI disclosure

Players punish hidden AI more than disclosed AI: reviews call out "dishonest" disclosures, and backlash concentrates on
AI that is hidden or unedited. This skill makes the disclosure accurate. It never helps hide AI use, minimize it
misleadingly, or get around a platform's rules.

## 1. Inventory
Walk the project with the team and fill `templates/ai-inventory.md`, one row per asset family:
art, textures, 3D models, animation, cutscenes, voice, music, sound effects, dialogue, quests, item text, store art,
trailer, translations, code. For each: AI used? (none / assisted / generated), which tool, how much human editing, and
does a player see or hear the result?

## 2. Map to the store's categories (Steam, as of January 2026)
- **Pre-generated**: AI-made content that ships in the game or on the store page (art, audio, text). Must follow the
  same content rules as everything else.
- **Live-generated**: content generated while the game runs. Requires describing the guardrails that prevent illegal
  content; players get an in-overlay report button.
- Tools used only behind the scenes (code assistants, efficiency tools) whose output players don't consume are not
  part of the disclosure.
Check the current rules on the platform before publishing; they change. Other stores (itch.io, Epic, consoles) have
their own; note each one.

## 3. Write it plainly
Template:
```
This game uses AI-generated content in: <areas>. <What it is, e.g. "background crowd voices" or "draft textures that
were repainted by our artist">. All characters, main art, writing and music are made by people: <names/roles or
"our team">. <If live-generated: what it generates and the guardrails.>
```
Be specific and short. Don't bury it; don't overstate human work. If the answer is "none", say so and keep the
inventory as proof.

## 4. Credits
List human contributors by role. If AI tools were used for shipped content, name the tool in the credits section for
that area.

## 5. Keep it true
Re-run the inventory whenever AI content is added or replaced, and update the store text the same day.
