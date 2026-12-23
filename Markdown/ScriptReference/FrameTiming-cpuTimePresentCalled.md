---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-cpuTimePresentCalled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-cpuTimePresentCalled.html"
source_sha256: 663672b6e72be83268e7ac58af4101d702aabdcaf4eefd2486b9b476849f8c9d
---

# [FrameTiming](FrameTiming.md).cpuTimePresentCalled

## Declaration

```csharp
public ulong cpuTimePresentCalled;
```

### Description

This is the CPU clock time at the point Present was called for the current frame.

The CPU clock time at the point `Present()` is called for the frame. This is the time at which Unity finishes submitting objects for rendering and informs the GPU that the frame can be presented to the user.  
  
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
