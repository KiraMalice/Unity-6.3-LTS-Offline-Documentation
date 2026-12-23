---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-firstSubmitTimestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-firstSubmitTimestamp.html"
source_sha256: cb80c44b8c22b8e1ac6ae95ad15e5cb9bd293ac721e52385fafa3c21963121c4
---

# [FrameTiming](FrameTiming.md).firstSubmitTimestamp

## Declaration

```csharp
public ulong firstSubmitTimestamp;
```

### Description

This is the CPU clock time of the time when the first job was submitted to GPU.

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
