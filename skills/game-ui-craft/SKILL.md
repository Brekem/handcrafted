---
name: game-ui-craft
description: Design or clean up game HUDs, menus and in-game text so they belong to the game's world instead of looking like a template or an AI mockup. Use when building or reviewing a HUD, main menu, options screen, inventory, shop, dialogue box or tooltip; when UI "looks generic", "looks like a website" or "looks AI-made".
---

# Game UI craft

The web has its AI look (purple gradients, glass cards, Inter everywhere). Games have theirs: glowing sci-fi panels on
a farming game, centered cards, tooltips that explain everything, pack icons in a different style. Make the UI feel
like an object from the game's world.

## Principles

1. **Belong to the world.** Ask "what would this be made of here?" A market town's shop UI is a chalkboard, a receipt,
   a hand-painted sign. Take materials, shapes and type from the setting and the style bible.
2. **One typeface family, chosen on purpose.** Avoid template defaults (Inter, Roboto, Montserrat, Poppins) unless the
   setting justifies them. Pair at most a display face and a text face. Check every glyph the game's languages need.
3. **Hierarchy by size, weight and position before color and effects.** If it needs a glow to be noticed, the layout
   is wrong.
4. **Say less.** Cut every label a player can infer. Tooltips state numbers and consequences, not definitions.
   Use the game's voice (see `writing-voice`), never neutral documentation tone.
5. **The HUD earns its pixels.** Show it when it matters (ammo when shooting, health when hurt) and fade it otherwise.
   Prefer diegetic or spatial cues (a light on the weapon, sound) over a number in a corner.
6. **Icons in one style.** Same stroke, perspective and palette. Replace pack icons that don't match.
7. **Readable on a TV and a 768p laptop.** Minimum text size, contrast, safe zones, and scaling that works.

## Remove on sight
- Gradients, glassmorphism, neon glows and rounded "SaaS" cards with no reason in the world.
- Generic sci-fi corner brackets and scanlines on a non-sci-fi game.
- Emoji as icons; mixed icon packs.
- Center-aligned paragraphs; walls of text in tutorials and menus.
- Placeholder words: "Lorem", "Item Name", "Description goes here", "Coming soon".
- Confirmations for actions that are reversible.

## Options menu (players check it in the first minute)
Resolution and window mode that actually change (and work in borderless), FOV, sensitivity and invert, remapping,
subtitles with size and background, colorblind modes, frame cap, V-Sync, upscaler and quality presets that state what
they do. Apply without restart where possible; say so when not. See `respect-player`.

## Check
Screenshot every screen. Remove the game world behind it: would anyone guess the game from the UI alone? If not, it's
generic. Read every string aloud in a character's voice: anything that sounds like a manual gets rewritten.
