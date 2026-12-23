---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.FrameTiming.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.FrameTiming.html"
source_sha256: 1ec2974172d02f3832916a58047f420f7175a316de7e34b3a7d1cf230b0c2bf4
---

# FrameTiming

struct in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

FrameTiming stores timing information about CPU, GPU, and the overall frame time.

### Properties

| Property | Description |
| --- | --- |
| [AverageCpuFrameTime](AdaptivePerformance.FrameTiming.AverageCpuFrameTime.md) | Returns the main thread CPU time as an average over the past 100 frames (in seconds). Returns -1.0f if this is not available (for example, in the first frame or directly after resume). The CPU time includes only the time the CPU spent executing Unity's main and/or render threads. |
| [AverageFrameTime](AdaptivePerformance.FrameTiming.AverageFrameTime.md) | The overall frame time as an average over the past 100 frames (in seconds). Returns -1.0f if no timing information is available (for example, in the first frame or directly after resume). |
| [AverageGpuFrameTime](AdaptivePerformance.FrameTiming.AverageGpuFrameTime.md) | Returns the overall frame time as an average over the past 100 frames (in seconds). Returns -1.0f if no timing information is available. The GPU time only includes the time the GPU spent on rendering a frame (for example, in the first frame or directly after resume). |
| [CurrentCpuFrameTime](AdaptivePerformance.FrameTiming.CurrentCpuFrameTime.md) | Returns the main thread CPU time of the last frame (in seconds). The CPU time includes only time the CPU spent executing Unity's main and/or render threads. Returns -1.0f if no timing information is available (for example, in the first frame or directly after resume). |
| [CurrentFrameTime](AdaptivePerformance.FrameTiming.CurrentFrameTime.md) | The overall frame time in seconds. Returns -1.0f if no timing information is available (for example, in the first frame or directly after resume). |
| [CurrentGpuFrameTime](AdaptivePerformance.FrameTiming.CurrentGpuFrameTime.md) | Returns the GPU time of the last completely rendered frame (in seconds). Returns -1.0f if no timing information is available. The GPU time only includes the time the GPU spent on rendering a frame (for example, in the first frame or directly after resume). |
