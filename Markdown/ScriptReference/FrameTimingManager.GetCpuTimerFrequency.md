---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTimingManager.GetCpuTimerFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTimingManager.GetCpuTimerFrequency.html"
source_sha256: bf6d1f8c99d03f55e3a4b9ff783ee953ad951ff793a5138e37b584087a8bd7db
---

# [FrameTimingManager](FrameTimingManager.md).GetCpuTimerFrequency

## Declaration

```csharp
public static ulong GetCpuTimerFrequency();
```

### Returns

**ulong**
CPU timer frequency for current platform.

### Description

This returns the frequency of CPU timer on the current platform. If the platform does not support returning this value it will return 0.

The following example demonstrates how to use `GetCpuTimerFrequency` to convert timestamps data to seconds.

```csharp
using UnityEngine;

class Example
{
    public static double TimestampToMilliseconds(ulong timestamp)
    {
         return (timestamp * 1000.0) / FrameTimingManager.GetCpuTimerFrequency();
    }

    public static double TimestampToSeconds(ulong timestamp)
    {
         return (timestamp * 1000.0 * 1000.0) / FrameTimingManager.GetCpuTimerFrequency();
    }
}
```
