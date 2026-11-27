---
name: store-page
description: Review and improve a game's store page (capsule art, screenshots, trailer, description, tags) so it shows the real game and avoids the tells players punish hardest. Use before a Steam/itch/Epic page goes live, for a Next Fest or demo, or when wishlists are low.
---

# Store page

Store and marketing images are where players are harshest about AI tells (a reported Steam review analysis ranks
them first; see `slop-audit/references/tells.md`). They are also the first thing anyone sees.

## Capsule and key art
- Made in the game's own style (or by an artist who knows it). A painterly capsule for a low-poly game reads as bait.
- Zoom to 200% on hands, faces, text and edges: no fused fingers, melted props, pseudo-letters, or objects that
  dissolve into the background.
- Logo readable at the smallest capsule size; one focal point.

## Screenshots
- Real gameplay from the current build, at the settings most players will use; no renders the game can't produce.
- First three screenshots show what you do (the verb), not a vista.
- Variety: places, moments, UI in context. Remove debug text and placeholder UI.

## Trailer
- Gameplay in the first 5 seconds. Real game audio; human voiceover or none.
- No upscaled or smeared footage. Captions for key beats.

## Description
- First line says what the player does and what is special, in the game's voice (see `writing-voice`; run its linter
  on the copy).
- Feature list with specifics, not adjectives. Mention accessibility and options.
- AI disclosure filled honestly (see `ai-disclosure`).

## Check
Show the page to someone who doesn't know the game for 10 seconds; ask what you do in it. If they can't say, the first
screenshot and first line are wrong.
