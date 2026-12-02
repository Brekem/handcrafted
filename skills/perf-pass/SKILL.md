---
name: perf-pass
description: Measure and fix the performance problems players hate in any game, AI or not: shader-compilation and traversal stutter, bad frame pacing and 1% lows, long "compiling shaders" waits, and options that don't apply. Also spends leftover headroom on visuals to hit a frame budget. Use for "optimize", "stutter", "low FPS", "hit 30/60", benchmark requests, or before release.
---

# Performance pass

Average FPS is not what players feel. They feel hitches, uneven frame pacing and settings that lie. Work from
measurements and keep the numbers. Batch changes and measure once; change one thing at a time only to isolate a
cause (which setting costs how many ms, or which change of a batch made it worse).

## 1. Set the budget with the owner
Write it down: target hardware (GPU, VRAM, CPU, RAM), resolution, preset, and targets for **average and 1% low**
(e.g. "Low, 1080p native: 30 fps 1% low; with upscaler: 60"). **Even first:** the target is met when the 1% low reaches it *and* stays within 20% of the average (1% low >=
0.8 x average). Only then is the leftover a visual budget, and spending it must not break either condition.
Spend it on what the style bible asks for (lighting, shadows, density) and re-measure after each step: stop when the
1% low is just above the target or the spread passes 20%, whichever comes first. If the average is high but the
1% low is more than 20% below it, the work is pacing (hitches, streaming, shaders), not more visuals.

## 2. Build a repeatable benchmark
- Fixed camera path through the heaviest places (town, combat, streaming boundaries), same seed, same time of day.
- Two laps: the first catches first-time hitches (shaders, streaming), the second is the comparable number.
- Record average, 1% low, worst frame, and the split game thread / render thread / GPU.
- Run windowed or fullscreen on the real GPU; offscreen GPU timings can lie. Close overlays that hook the GPU.
- Save every result with date, build and settings (e.g. `docs/perf/<date>.json`).
Engine recipes: `references/unreal.md`, `references/godot.md`, `references/unity.md`.

## 3. Find the limiter
- Game thread bound: too many ticking actors, AI, physics, animation on unseen characters. Throttle by distance
  and visibility, pool objects, avoid per-frame searches.
- Render thread bound: draw calls, too many unique materials, dynamic shadows from many lights.
- GPU bound: resolution, shadows, GI and reflections, overdraw, post-process. Upscalers (TSR, FSR, DLSS, XeSS)
  move the budget; frame generation helps smoothness, not latency.
- Hitches: shader compilation (precache PSOs / warm up in loading), streaming I/O, garbage collection, spawning.

## 4. Things players notice first (check every release)
- First minute stutter: warm shaders during loading with a real progress bar and an estimate.
- Settings that don't apply: resolution in borderless, quality presets, upscaler switches. Each option must visibly
  change something or explain why it can't.
- Frame cap and V-Sync that behave; no forced 30.
- A benchmark mode or at least an FPS counter players can turn on.

## 5. Report
Before/after table (average, 1% low, worst, GT/RT/GPU) per preset, what changed, what it cost visually, and what was
not measured. Never claim "fixed" without a second lap that shows it.
