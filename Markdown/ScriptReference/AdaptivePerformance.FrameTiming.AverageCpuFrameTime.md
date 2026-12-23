---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.AverageCpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.AverageCpuFrameTime.html"
source_sha256: b0540422ec9a9e7c28f671e70a85d86c25d36f9ec07731bdc76bd2c67f8c5596
---

# [FrameTiming](AdaptivePerformance.FrameTiming.md).AverageCpuFrameTime

## Declaration

```csharp
public float AverageCpuFrameTime;
```

### Description

Returns the main thread CPU time as an average over the past 100 frames (in seconds).
Returns `-1.0f` if this is not available (for example, in the first frame or directly after resume).
The CPU time includes only the time the CPU spent executing Unity's main and/or render threads.
