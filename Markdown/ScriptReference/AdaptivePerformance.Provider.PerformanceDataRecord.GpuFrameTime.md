---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuFrameTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuFrameTime.html"
source_sha256: 7f52634cc415d4b6f3969827c322511762a0c3532c179d0f6c6cf8b22a1a8922
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).GpuFrameTime

## Declaration

```csharp
public float GpuFrameTime;
```

### Description

The time in seconds spent by the GPU for rendering the last complete frame.
Has changed when [Feature.GpuFrameTime](AdaptivePerformance.Provider.Feature.GpuFrameTime.md) bit is set in ChangeFlags.
