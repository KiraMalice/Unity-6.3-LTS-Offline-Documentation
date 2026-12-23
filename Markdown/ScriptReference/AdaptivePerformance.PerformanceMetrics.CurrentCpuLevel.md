---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceMetrics.CurrentCpuLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceMetrics.CurrentCpuLevel.html"
source_sha256: 7a0ff516a7d89fec82f222c7fe3732e0dcc22c542a242d84c42fc50b28718fa8
---

# [PerformanceMetrics](AdaptivePerformance.PerformanceMetrics.md).CurrentCpuLevel

## Declaration

```csharp
public int CurrentCpuLevel;
```

### Description

Current CPU performance level.
This value updates once per frame when changes are applied to [IDevicePerformanceControl.CpuLevel](AdaptivePerformance.IDevicePerformanceControl.CpuLevel.md).
Value in the range [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceControl.MaxCpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxCpuPerformanceLevel.md)] or [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md).
