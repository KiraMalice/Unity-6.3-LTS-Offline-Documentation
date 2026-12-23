---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-cpuRenderThreadFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-cpuRenderThreadFrameTime.html"
source_sha256: 5053b78e5f0d023842aa6a768ce80360c89aad8ffae1f91068037ed729ec8367
---

# [FrameTiming](FrameTiming.md).cpuRenderThreadFrameTime

## Declaration

```csharp
public double cpuRenderThreadFrameTime;
```

### Description

The frame time between start of the work on the render thread and when Present was called, in ms.

Use to get the total amount of time between the first work request submitted to the render thread and the time when the Present() function is called.  
  
This metric is also exposed as **CPU Render Thread Frame Time** profiler counter.  
  
Additional resources: [Get frame timing data](../Manual/frame-timing-manager-get-timing-data.md).
