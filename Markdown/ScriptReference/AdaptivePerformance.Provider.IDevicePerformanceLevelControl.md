---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.html"
source_sha256: 19b9f84783b34860e9428a824239e301a9038edc1d1b2986719cc18a377ea63e
---

# IDevicePerformanceLevelControl

interface in
UnityEngine.AdaptivePerformance.Provider

## Declaration

```csharp

```

### Description

The device performance level control lets you change CPU and GPU levels and informs you about the current levels.

### Properties

| Property | Description |
| --- | --- |
| [MaxCpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxCpuPerformanceLevel.md) | Maximum supported CPU performance level. This should not change after startup. Constants.UnknownPerformanceLevel in case performance levels are not supported. Value in the range of Constants.MinCpuPerformanceLevel, 10]. |
| [MaxGpuPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxGpuPerformanceLevel.md) | Maximum supported GPU performance level. This should not change after startup. Constants.UnknownPerformanceLevel in case performance levels are not supported. Value in the range of Constants.MinGpuPerformanceLevel, 10]. |

### Public Methods

| Method | Description |
| --- | --- |
| [EnableCpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableCpuBoost.md) | Request a CPU performance boost. |
| [EnableGpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableGpuBoost.md) | Request a GPU performance boost. |
| [SetPerformanceLevel](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.SetPerformanceLevel.md) | Request a performance level change. If Constants.UnknownPerformanceLevel is passed, the subsystem picks the level to be used. |
