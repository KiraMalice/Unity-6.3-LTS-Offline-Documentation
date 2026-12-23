---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-cpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-cpuFrameTime.html"
source_sha256: eabd8e5fb3c7271cc801027d44f2ccf64c57cf3847a340c4c499ab7758f01599
---

# [FrameTiming](FrameTiming.md).cpuFrameTime

## Declaration

```csharp
public double cpuFrameTime;
```

### Description

This is the total CPU frame time calculated as the time between ends of two frames, which includes all waiting time and overheads, in ms.

This metric is also exposed as **CPU Total Frame Time** profiler counter.  
  
Time spent while the application is paused (via `Application.Pause`) is excluded. The value reported for the first frame after resuming from a pause reflects only the actual frame work time.  
  
Additional resources: [Get frame timing data](../Manual/frame-timing-manager-get-timing-data.md).
