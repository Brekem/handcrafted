---
name: art-direction
description: Give a game one coherent, intentional visual identity and remove the default-engine and asset-pack look. Use when a game "looks generic", "looks like every Unreal game", mixes styles, or when writing or enforcing a style bible; when choosing lighting, palette, post-process or which assets to keep, modify or cut.
---

# Art direction

Players forgive low fidelity; they do not forgive incoherence. A cheap game with one clear look reads as cared-for. An
expensive-looking game made of mismatched packs reads as AI or asset-flip.

## 1. Write the style bible first (one page)

Copy `templates/style-bible.md` into the project and fill it with the team. Decide, in words a contractor could follow:
- **Pillars**: three adjectives that are not "realistic" or "beautiful" (e.g. "sun-bleached, crowded, handmade").
- **Palette**: 5-7 colors with roles (dominant, accent, danger, UI). Everything else is a tint of these.
- **Shape language**: what is round, what is sharp, what is big. Silhouettes readable in black.
- **Light**: time-of-day story, key/fill ratio, what never happens (no flat noon everywhere).
- **Materials**: how worn, how saturated, roughness range. One rule for edges and dirt.
- **References**: real photos and art from the setting, not other games' screenshots.

## 2. Hunt the default look

Check each and change it on purpose (engine notes in `perf-pass/references/`):
- Sky, sun angle and color left at engine defaults; one time of day everywhere.
- Default auto-exposure, bloom and vignette; untouched color grading (no LUT, no grade).
- Fog off, or default fog; no atmospheric depth.
- Marketplace/pack assets used as shipped: same materials, same colors as the store screenshots. Re-tint to the
  palette, add wear, swap materials, kitbash, or cut.
- Every surface the same roughness; no grime where hands and feet go.

## 3. Unify mixed sources

For each asset family (characters, props, buildings, vegetation, UI, VFX):
1. Put five examples side by side in one screenshot.
2. Ask: same palette? same detail density? same edge treatment? same lighting response?
3. Fix the outliers by re-tinting, simplifying detail, or replacing. If one family can't match, change the bible or
   cut the family. Never ship two "painted" styles.

## 4. Light to tell the story

- Pick a time of day per place and mean it. Golden hour for arrivals, overcast for dread, hard noon only on purpose.
- Give every important place a light motivation you can name (the shop sign, a window, a fire).
- Use contrast to lead the eye to the goal instead of UI markers.

## 5. Check

Capture the same 10 screenshots before and after. Convert to grayscale: the hierarchy should still read. Put them
next to three reference images: do they feel like the same world? Report what changed and what still breaks the bible.

## Rules
- Prefer cutting an off-style asset to keeping it.
- Do not replace art with generated art to "match the style"; that trades one tell for a worse one.
- Keep a short `docs/art-decisions.md` log: what you changed and why, so the look survives future contributors.
