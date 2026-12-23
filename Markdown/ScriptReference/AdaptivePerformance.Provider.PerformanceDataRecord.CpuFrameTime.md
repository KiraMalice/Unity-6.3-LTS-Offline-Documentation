---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuFrameTime.html"
source_sha256: 80ae6e3aa2ff87bf72337ce1b71d1465149e2f4eb3c4bb187c15d7e4afe66dc9
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).CpuFrameTime

## Declaration

```csharp
public float CpuFrameTime;
```

### Description

The time in seconds spent by the CPU for rendering the last complete frame.
Has changed when [Feature.CpuFrameTime](AdaptivePerformance.Provider.Feature.CpuFrameTime.md) bit is set in ChangeFlags.
