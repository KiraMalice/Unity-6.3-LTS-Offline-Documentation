---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.AverageFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.AverageFrameTime.html"
source_sha256: fe7d4dbd269c66363b8738c8dae628750fbb1b0e3352bf787a7feeec3ef5544b
---

# [FrameTiming](AdaptivePerformance.FrameTiming.md).AverageFrameTime

## Declaration

```csharp
public float AverageFrameTime;
```

### Description

The overall frame time as an average over the past 100 frames (in seconds).
Returns -1.0f if no timing information is available (for example, in the first frame or directly after resume).
