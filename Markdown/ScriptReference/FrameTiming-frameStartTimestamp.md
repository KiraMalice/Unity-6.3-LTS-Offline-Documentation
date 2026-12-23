---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTiming-frameStartTimestamp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTiming-frameStartTimestamp.html"
source_sha256: d9d975a7076a475f2e9e7c417c281e111ca2fdf696b9dac78604a7fcea74961e
---

# [FrameTiming](FrameTiming.md).frameStartTimestamp

## Declaration

```csharp
public ulong frameStartTimestamp;
```

### Description

This is the CPU clock time of the time when the frame was started.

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
