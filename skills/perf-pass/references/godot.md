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
