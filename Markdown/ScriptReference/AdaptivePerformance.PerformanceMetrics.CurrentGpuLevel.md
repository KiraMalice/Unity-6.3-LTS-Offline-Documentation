---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceMetrics.CurrentGpuLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceMetrics.CurrentGpuLevel.html"
source_sha256: e528b06ab74c53181fcfcc5d604d41d31362132a70e2d854710e9ba90b6559d0
---

# [PerformanceMetrics](AdaptivePerformance.PerformanceMetrics.md).CurrentGpuLevel

## Declaration

```csharp
public int CurrentGpuLevel;
```

### Description

Current GPU performance level.
This value updates once per frame when changes are applied to [IDevicePerformanceControl.GpuLevel](AdaptivePerformance.IDevicePerformanceControl.GpuLevel.md).
Value in the range [Constants.MinGpuPerformanceLevel](AdaptivePerformance.Constants.MinGpuPerformanceLevel.md), [IDevicePerformanceControl.MaxGpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxGpuPerformanceLevel.md)] or [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md).
