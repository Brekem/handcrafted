# The tells catalog

What players read as AI-made, low-effort or disrespectful, grouped by area, ordered by how hard players punish the
area. Each line is something you can point at in a screenshot, a file or a recording.

Weights (share of negative AI-mentioning Steam reviews that do not recommend, by what the AI was used for):
store/marketing 92, cutscenes 78, in-game art 66, voice 61, writing 57, music 49. Performance and player-respect
issues are weighted 80 here: they draw negative reviews on their own.

## Store page and marketing (92)
- Capsule or key art with AI artifacts: extra or fused fingers, melted hands, asymmetric eyes, jewelry or straps that
  merge into skin, text-like squiggles, background objects that dissolve.
- Key art in a style the game itself does not have (painterly capsule, low-poly game).
- Screenshots that are renders or "bullshots" not achievable in play.
- Trailer with AI voiceover, stock "epic" music with no relation to the game, or AI-upscaled footage (smeared detail).
- Description copy with LLM cadence: "embark on an unforgettable journey", "a rich tapestry", "delve", "immerse
  yourself", triads of adjectives, every paragraph ending on a slogan.
- No real gameplay in the first three screenshots.

## Cutscenes (78)
- Morphing between frames, inconsistent faces of the same character, hands and props that change shape.
- Lip sync that does not match, or mouths flapping on generated audio.
- Camera language that never varies (slow push-in on everything).

## In-game art (66)
- Style mixing: characters, props, UI and environment from different visual languages (realistic props in a stylized
  world, three different "painted" looks).
- Default-engine look: untouched sky and sun, default auto-exposure and bloom, flat midday lighting everywhere, the
  same marketplace/pack assets every other game uses, unmodified.
- Texture tells: repeating patterns with no breakup, generated textures with soft nonsense detail, signage with
  pseudo-letters.
- Characters with the same face or body, no silhouette variety.
- Props with no wear, no story, placed on a grid.

## Voice (61)
- Flat prosody, wrong emphasis, no breath, every line at the same pitch and pace.
- Same voice across characters with pitch shifted.
- Mispronounced names and local words; accent that doesn't match the setting.

## Writing (57)
- LLM vocabulary: delve, tapestry, testament, vibrant, bustling, intricate, unwavering, beacon, "a symphony of".
- LLM structure: rule of three, "It's not just X, it's Y", every NPC wraps up with a moral, em dashes everywhere.
- Quest templates with no stakes: fetch 10, kill 10, talk to X, all phrased the same way.
- NPCs who all sound like the same polite narrator. No slang, no dialect, no lies, no jokes that land.
- Lore dumps on first meeting.

## Music (49)
- Generic loops with no themes, no motifs tied to places or characters.
- Wrong mood for the scene, no dynamics with gameplay.
- Same track in every area.

## Generic UI (counts with in-game art, 66)
- Template fonts (Inter, Roboto, Montserrat) and template layouts (centered card with a glowing button).
- Purple/blue gradients, glassmorphism and neon glow with no link to the game's world.
- Too much text: tooltips that explain the obvious, menus that read like documentation.
- Icons from a generic pack in a different style from the game.

## Performance (80)
- Shader-compilation stutter on first sight of things; traversal stutter when streaming.
- Unstable frame pacing even when average FPS is high; poor 1% lows.
- A "compiling shaders" wait of minutes with no progress or explanation.
- Options that do nothing (resolution locked in borderless, settings that do not apply until restart, unexplained).

## Player respect (80)
- Unskippable intros, logos, cutscenes and tutorials; text walls in tutorials.
- No remapping, no FOV slider, no subtitles or tiny ones, no colorblind support.
- "Yellow paint" everywhere and hand-holding that never stops.
- Saves that can be lost, no pause in single-player.

## Sources
- Steam review analysis by use (store 92%, cutscenes 78%, art 66%, voice 61%, writing 57%, music 49%):
  https://indieforgames.com/steam-ai-art-backlash/
- Player Perceptions of Generative AI in Games: A Steam Review Analysis (600 reviews; "lazy", "soulless", cascade of
  distrust, preference for human work): https://arxiv.org/pdf/2608.11539
- Quantic Foundry survey, 1.75M gamers (62.7% very negative; dialogue 83%, quests 77% negative):
  https://quanticfoundry.com/2025/12/18/gen-ai/
- Steam AI disclosure (pre-generated vs live-generated, January 2026):
  https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/
- Shader compilation stutter and UE5 sameness:
  https://www.pcgamer.com/hardware/graphics-cards/stutters-and-hitches-in-unreal-engine-5-games-should-become-rarer-over-time-due-to-epics-continuous-updates-but-well-still-see-them-for-a-while-because-of-the-way-games-are-made
- Tutorials and unskippable content: https://www.pcgamer.com/uk/tutorials-are-becoming-the-bane-of-my-existence/
