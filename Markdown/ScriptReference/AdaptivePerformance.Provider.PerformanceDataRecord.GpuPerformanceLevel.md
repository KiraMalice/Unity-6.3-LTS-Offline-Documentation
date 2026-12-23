---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuPerformanceLevel.html"
source_sha256: cd718d48333c7154943c44370902f5a73b987aec968987e496aa7c6f7d81e206
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).GpuPerformanceLevel

## Declaration

```csharp
public int GpuPerformanceLevel;
```

### Description

The currently active GPU performance level. This is typically the value previously set with [IDevicePerformanceLevelControl.SetPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.md) once the levels are successfully applied.
Adaptive Performance might also change this level on its own. This typically happens when the device is thermal throttling or when [IDevicePerformanceLevelControl.SetPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.md) failed.
GPU performance level has a value in the range of [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceLevelControl.MaxGpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxGpuPerformanceLevel.md)], or [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md).
A value of [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) means that Adaptive Performance took control of performance levels.
GPU performance level has changed when [Feature.GpuPerformanceLevel](AdaptivePerformance.Provider.Feature.GpuPerformanceLevel.md) bit is set in ChangeFlags.
