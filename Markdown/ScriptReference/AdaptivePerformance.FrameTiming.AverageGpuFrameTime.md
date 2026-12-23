---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.AverageGpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.AverageGpuFrameTime.html"
source_sha256: 8f3404f4da5b6857e10c17ca8b634cd81aecf0f3931cdf49256e93abdea27e54
---

# [FrameTiming](AdaptivePerformance.FrameTiming.md).AverageGpuFrameTime

## Declaration

```csharp
public float AverageGpuFrameTime;
```

### Description

Returns the overall frame time as an average over the past 100 frames (in seconds).
Returns `-1.0f` if no timing information is available.
The GPU time only includes the time the GPU spent on rendering a frame (for example, in the first frame or directly after resume).
