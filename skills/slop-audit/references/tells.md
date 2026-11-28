# The tells catalog

What players read as AI-made, low-effort or disrespectful, grouped by area. Each line is something you can point at
in a screenshot, a file or a recording.

Weights (1-5) are this plugin's heuristic, not measured rates: an area scores higher the earlier players see it and
the more it decides whether they buy or keep playing. The store page is seen first by everyone; music is noticed
last. Performance and player respect get 4 because they draw negative reviews with or without AI. Change the weights
for your game if you have better data (your own reviews, playtests).

## Store page and marketing (5)
- Capsule or key art with AI artifacts: extra or fused fingers, melted hands, asymmetric eyes, jewelry or straps that
  merge into skin, text-like squiggles, background objects that dissolve.
- Key art in a style the game itself does not have (painterly capsule, low-poly game).
- Screenshots that are renders or "bullshots" not achievable in play.
- Trailer with AI voiceover, stock "epic" music with no relation to the game, or AI-upscaled footage (smeared detail).
- Description copy with LLM cadence: "embark on an unforgettable journey", "a rich tapestry", "delve", "immerse
  yourself", triads of adjectives, every paragraph ending on a slogan.
- No real gameplay in the first three screenshots.

## Cutscenes (4)
- Morphing between frames, inconsistent faces of the same character, hands and props that change shape.
- Lip sync that does not match, or mouths flapping on generated audio.
- Camera language that never varies (slow push-in on everything).

## In-game art (4)
- Style mixing: characters, props, UI and environment from different visual languages (realistic props in a stylized
  world, three different "painted" looks).
- Default-engine look: untouched sky and sun, default auto-exposure and bloom, flat midday lighting everywhere, the
  same marketplace/pack assets every other game uses, unmodified.
- Texture tells: repeating patterns with no breakup, generated textures with soft nonsense detail, signage with
  pseudo-letters.
- Characters with the same face or body, no silhouette variety.
- Props with no wear, no story, placed on a grid.

## Voice (3)
- Flat prosody, wrong emphasis, no breath, every line at the same pitch and pace.
- Same voice across characters with pitch shifted.
- Mispronounced names and local words; accent that doesn't match the setting.

## Writing (3)
- LLM vocabulary: delve, tapestry, testament, vibrant, bustling, intricate, unwavering, beacon, "a symphony of".
- LLM structure: rule of three, "It's not just X, it's Y", every NPC wraps up with a moral, em dashes everywhere.
- Quest templates with no stakes: fetch 10, kill 10, talk to X, all phrased the same way.
- NPCs who all sound like the same polite narrator. No slang, no dialect, no lies, no jokes that land.
- Lore dumps on first meeting.

## Music (2)
- Generic loops with no themes, no motifs tied to places or characters.
- Wrong mood for the scene, no dynamics with gameplay.
- Same track in every area.

## Generic UI (4)
- Template fonts (Inter, Roboto, Montserrat) and template layouts (centered card with a glowing button).
- Purple/blue gradients, glassmorphism and neon glow with no link to the game's world.
- Too much text: tooltips that explain the obvious, menus that read like documentation.
- Icons from a generic pack in a different style from the game.

## Performance (4)
- Shader-compilation stutter on first sight of things; traversal stutter when streaming.
- Unstable frame pacing even when average FPS is high; poor 1% lows.
- A "compiling shaders" wait of minutes with no progress or explanation.
- Options that do nothing (resolution locked in borderless, settings that do not apply until restart, unexplained).

## Player respect (4)
- Unskippable intros, logos, cutscenes and tutorials; text walls in tutorials.
- No remapping, no FOV slider, no subtitles or tiny ones, no colorblind support.
- "Yellow paint" everywhere and hand-holding that never stops.
- Saves that can be lost, no pause in single-player.

## Sources
- Bazzaz & Cooper, "Player Perceptions of Generative AI in Games: A Steam Review Analysis" (arXiv, Aug 2026):
  508,192 English reviews; thematic analysis of 600 finds players read generative AI as low developer investment.
  https://arxiv.org/abs/2608.11539
- Earlier versions of this plugin quoted per-area figures (92/78/66/61/57/49%) attributed to
  indieforgames.com/steam-ai-art-backlash. That page does not contain them; they were removed in 0.3.0. Its one
  Steam figure (25% higher negative-to-positive ratio for games with AI content, 500+ games) names no source.
- Steam AI disclosure (pre-generated vs live-generated, January 2026):
  https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/
- Shader compilation stutter and UE5 sameness:
  https://www.pcgamer.com/hardware/graphics-cards/stutters-and-hitches-in-unreal-engine-5-games-should-become-rarer-over-time-due-to-epics-continuous-updates-but-well-still-see-them-for-a-while-because-of-the-way-games-are-made
- Tutorials and unskippable content: https://www.pcgamer.com/uk/tutorials-are-becoming-the-bane-of-my-existence/
