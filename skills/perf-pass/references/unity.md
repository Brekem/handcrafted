# Unity recipes

## Measure
- Profiler (CPU/GPU/Memory) attached to a development build, not the editor; Frame Debugger for draw calls.
- Benchmark: a scripted camera path that records `Time.unscaledDeltaTime` per frame to CSV; compute average, 1% low,
  worst. Run in a player build with V-Sync off (`QualitySettings.vSyncCount = 0`, `Application.targetFrameRate = -1`).

## Stutter
- Shader variant compilation: collect variants with a `ShaderVariantCollection` and warm them up during loading;
  strip unused variants to cut build size and warm-up time.
- GC spikes: avoid allocations in `Update` (LINQ, string concat, boxing); use pooling (`ObjectPool<T>`).
- Addressables/asset loading on the main thread: load async ahead of time.

## Common costs
- URP/HDRP: shadow cascades and distance, SSAO, volumetrics, additional lights per object, MSAA, render scale.
- Upscalers: URP/HDRP built-in (FSR 1, STP in URP 17+, DLSS in HDRP).
- Too many SetPass calls: SRP Batcher on, GPU instancing for repeated props.

## Default look
- Default skybox and default Volume profile; untouched URP template lighting. Set tonemapping, color grading, fog and
  light colors on purpose.
