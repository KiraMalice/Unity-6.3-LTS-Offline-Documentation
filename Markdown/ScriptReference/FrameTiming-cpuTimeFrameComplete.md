---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-cpuTimeFrameComplete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-cpuTimeFrameComplete.html"
source_sha256: b22d31778a5be086fb2b6eccc0f89fc28b3faf4f215e1d93c930f76581f89b9d
---

# [FrameTiming](FrameTiming.md).cpuTimeFrameComplete

## Declaration

```csharp
public ulong cpuTimeFrameComplete;
```

### Description

This is the CPU clock time at the point GPU finished rendering the frame and interrupted the CPU.

The CPU clock time at the point when the GPU finishes rendering the frame. On most platforms, this value is calculated and equals [firstSubmitTimestamp](FrameTiming-firstSubmitTimestamp.md) + [gpuFrameTime](FrameTiming-gpuFrameTime.md).  
  
Use [FrameTimingManager.GetCpuTimerFrequency](FrameTimingManager.GetCpuTimerFrequency.md) to convert timestamps to seconds.

```csharp
using UnityEngine;

class Example
{
    static readonly double k_CpuTimerFrequency = FrameTimingManager.GetCpuTimerFrequency();

    public static double TimestampToMilliseconds(ulong timestamp)
    {
         return (timestamp * 1000.0) / k_CpuTimerFrequency;
    }
}
```
