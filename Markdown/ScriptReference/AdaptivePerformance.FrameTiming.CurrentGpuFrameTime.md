---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.CurrentGpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.CurrentGpuFrameTime.html"
source_sha256: 774a78f95980388ace7ef4d84fea87f94f7ed9485ac0bbda0a9d9c5d1c6384a8
---

# [FrameTiming](AdaptivePerformance.FrameTiming.md).CurrentGpuFrameTime

## Declaration

```csharp
public float CurrentGpuFrameTime;
```

### Description

Returns the GPU time of the last completely rendered frame (in seconds).
Returns `-1.0f` if no timing information is available.
The GPU time only includes the time the GPU spent on rendering a frame (for example, in the first frame or directly after resume).
