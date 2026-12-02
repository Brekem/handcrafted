# Unreal Engine 5 recipes

## Measure
- `stat unit` (Game, Draw, GPU, RHIT), `stat fps`, `stat gpu`; `ProfileGPU` for a one-frame breakdown.
- Unreal Insights: launch with `-trace=cpu,gpu,frame,loadtime,file -statnamedevents`, open the `.utrace`.
- Automated: run the game with `-game -ResX=1920 -ResY=1080 -windowed -ExecCmds="t.MaxFPS 0,r.VSync 0,Scalability 2"`
  and a camera path that logs per-frame times; compute average, 1% low and worst yourself.
- Offscreen screenshots for audits: `-RenderOffscreen` with a capture command (timings from offscreen runs are not
  reliable for GPU cost).

## Stutter
- PSO precaching appeared in 5.1-5.2 (experimental first) and is on by default in recent 5.x (check `r.PSOPrecaching` in your version); still
  warm critical materials during loading. Bundle a PSO cache for
  shipping builds when the project allows.
- Watch for `LogStreaming` hitches; move heavy loads behind loading screens or async load them earlier.
- Garbage collection spikes: avoid spawning/destroying many UObjects per frame; pool.

## Common GPU costs
- Lumen GI/reflections quality, Virtual Shadow Maps (`r.Shadow.Virtual.Enable`), Nanite on low-end, volumetric fog,
  screen percentage. Test each with the bench, one at a time.
- Upscalers: `r.ScreenPercentage` with TSR, or the FSR/DLSS/XeSS plugins. Two upscaler plugins can fight: e.g. FSR's
  reactive mask routing reflections through another plugin's denoiser can crash; disable what you don't use.

## Default-look checklist (pairs with art-direction)
- Sky Atmosphere and Directional Light left at defaults; Exponential Height Fog absent or default.
- Post Process Volume: auto-exposure range, bloom, vignette, no LUT/grade.
- Marketplace materials unmodified.

## Options that must work
- `UGameUserSettings`: in `WindowedFullscreen` the resolution is the desktop's; a resolution selector there must switch
  to `Fullscreen` or scale the render resolution, never silently do nothing.
- Apply quality presets with `SetOverallScalabilityLevel` + `ApplySettings`; re-apply custom cvars after, since
  ApplySettings resets some (e.g. screen percentage).
