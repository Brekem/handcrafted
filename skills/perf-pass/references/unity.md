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

## Frame pacing
- Pick one limiter: either `QualitySettings.vSyncCount` (1 = every refresh) or `Application.targetFrameRate`, not
  both; targetFrameRate is ignored when vSyncCount > 0 on desktop.
- Move cameras in `LateUpdate` and turn on Rigidbody interpolation for anything the camera follows, or physics at
  50 Hz (default `fixedDeltaTime` 0.02) jitters on 60/144 Hz displays.
- Android: enable Optimized Frame Pacing in Player Settings.
- Turn on incremental GC (Player Settings) so collections spread across frames instead of one spike.

## Shader warm-up beyond variant collections
- Unity 6 can record the graphics pipeline states a play session uses (`GraphicsStateCollection`) and warm them up on
  the next launch; useful on DX12/Vulkan/Metal where `ShaderVariantCollection.WarmUp` is not enough. Check the docs
  for your version.

## Check
- Development build with the Profiler attached for finding the cause; a non-development build for the numbers you
  report. Same camera path, average, 1% low, worst frame.
