---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.html"
source_sha256: 9c52685d8d5ff91e97d47177367c4ab5d066836bed29775048fbd437bb4715c5
---

# [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md).SetPerformanceLevel

## Declaration

```csharp
public bool SetPerformanceLevel(ref int cpu,
ref int gpu);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cpu | The new performance level. Can be [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) or range of [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceLevelControl.MaxCpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxCpuPerformanceLevel.md)]. If [Feature.CpuPerformanceLevel](AdaptivePerformance.Provider.Feature.CpuPerformanceLevel.md) is not supported (see [AdaptivePerformanceSubsystem.Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Capabilities.md)), this parameter is ignored. |
| gpu | The new performance level. Can be [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) or range of [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceLevelControl.MaxGpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxGpuPerformanceLevel.md)]. If [Feature.GpuPerformanceLevel](AdaptivePerformance.Provider.Feature.GpuPerformanceLevel.md) is not supported (see [AdaptivePerformanceSubsystem.Capabilities](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Capabilities.md)), this parameter is ignored. |

### Returns

**bool**
Returns true on success. When this fails, it means that the system took control of the active performance levels.

### Description

Request a performance level change.
If [Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) is passed, the subsystem picks the level to be used.
