---
description: Measure performance against an agreed budget, find the limiter, and fix stutter and the biggest costs.
argument-hint: "[target, e.g. '60 fps 1080p on RTX 3050'; empty = ask]"
---

Use the `perf-pass` skill. Budget: $ARGUMENTS (if empty, ask the owner for target hardware, resolution and frame rate
before measuring).

Detect the engine and load the matching reference (Unreal, Godot or Unity). Run the repeatable benchmark before and
after every change and report average, 1% low and worst frame. Never claim a gain you didn't measure.
