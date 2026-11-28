# Godot 4 recipes

## Measure
- Debugger > Monitors (FPS, process/physics time, draw calls, video memory) and the Profiler for script cost.
- `--print-fps` on the command line; for a benchmark, a script that moves the camera along a `Path3D` and logs
  `Performance.get_monitor(Performance.TIME_PROCESS)` and frame times to a file.
- Visual profiler (GPU) for render passes.

## Stutter
- Shader compilation hitches: enable the shader cache (default) and warm materials during loading by showing them
  once off-screen; Godot 4.4+ ubershaders reduce first-use stutter.
- Avoid `instantiate()` bursts during play; pool scenes.

## Common costs
- SDFGI, VoxelGI, SSR, SSAO, volumetric fog, shadow atlas size, MSAA. Toggle one at a time with the bench.
- Use `Viewport.scaling_3d_mode` (FSR 1/2) and `scaling_3d_scale` for an upscaler.
- Too many unique materials and lights; use MultiMesh for repeated props.

## Default look
- Default `Environment` (procedural sky, no tonemap choice, no adjustments). Pick a tonemapper (Filmic/ACES/AgX),
  set exposure, glow and fog deliberately.

## Frame pacing
- Jitter with smooth FPS usually means the physics tick (`physics/common/physics_ticks_per_second`, 60 by default)
  doesn't match the display. Turn on physics interpolation (Project Settings > Physics > Common, 3D supported since
  4.4) instead of raising the tick rate.
- Move the camera in `_process` (or with interpolation), not in `_physics_process`, or it stutters on 120/144 Hz.
- Cap with `Engine.max_fps` (or V-Sync) to stop uneven frame times when the GPU has headroom; test with V-Sync on and
  off, because players use both.

## Loading and streaming
- Load the next area in the background with `ResourceLoader.load_threaded_request()` and swap when
  `load_threaded_get_status()` says it is done. Synchronous `load()` during play is a common traversal hitch.
- Godot 4.4+ also precompiles pipelines for materials it sees at load time; materials created at runtime still pay on
  first draw, so show them once behind the loading screen.

## Check
- Same camera path, same scene, release export (not the editor), V-Sync off: average, 1% low, worst frame. Compare
  before/after each change.
