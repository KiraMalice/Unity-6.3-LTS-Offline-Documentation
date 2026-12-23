---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuPerformanceLevel.html"
source_sha256: eb13781d36a9ca196312368fc6637c3acc0e0d3d1ce35590d0761324894deb1a
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).CpuPerformanceLevel

## Declaration

```csharp
public int CpuPerformanceLevel;
```

### Description

The currently active CPU performance level. This is typically the value previously set with [IDevicePerformanceLevelControl.SetPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.md) once the levels are successfully applied.
Adaptive Performance might also change this level on its own. This typically happens when the device is thermal throttling or when [IDevicePerformanceLevelControl.SetPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.md) failed.
CPU performance level has a value in the range of [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceLevelControl.MaxCpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxCpuPerformanceLevel.md)], or [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md).
A value of [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) means that Adaptive Performance took control of performance levels.
CPU performance level has changed when [Feature.CpuPerformanceLevel](AdaptivePerformance.Provider.Feature.CpuPerformanceLevel.md) bit is set in ChangeFlags.
