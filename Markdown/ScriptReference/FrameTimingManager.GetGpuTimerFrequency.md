---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrameTimingManager.GetGpuTimerFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrameTimingManager.GetGpuTimerFrequency.html"
source_sha256: ac2cb0b7e992ac516a2e09e4099b0e507994b98798b2a288ace6426fbff7f9ac
---

# [FrameTimingManager](FrameTimingManager.md).GetGpuTimerFrequency

## Declaration

```csharp
public static ulong GetGpuTimerFrequency();
```

### Returns

**ulong**
GPU timer frequency for current platform.

### Description

This returns the frequency of GPU timer on the current platform. Currently always 1000000000.
