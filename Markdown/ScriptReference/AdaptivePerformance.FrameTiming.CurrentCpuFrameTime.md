---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.CurrentCpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.CurrentCpuFrameTime.html"
source_sha256: 1b5573405b75729245ec64231c6d26d25fce5f7f7772a1ba20a73751f32d8492
---

# [FrameTiming](AdaptivePerformance.FrameTiming.md).CurrentCpuFrameTime

## Declaration

```csharp
public float CurrentCpuFrameTime;
```

### Description

Returns the main thread CPU time of the last frame (in seconds).
The CPU time includes only time the CPU spent executing Unity's main and/or render threads.
Returns `-1.0f` if no timing information is available (for example, in the first frame or directly after resume).
