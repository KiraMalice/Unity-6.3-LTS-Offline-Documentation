---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceLevelChangeEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceLevelChangeEventArgs.html"
source_sha256: f85cc6a1b69652dd01a6c4095045e14a9b30ce64a9faa5952c86fa5e5d458739
---

# PerformanceLevelChangeEventArgs

struct in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Arguments for the performance level change event. These are used in the [PerformanceLevelChangeHandler](AdaptivePerformance.PerformanceLevelChangeHandler.md).

### Properties

| Property | Description |
| --- | --- |
| [CpuLevel](AdaptivePerformance.PerformanceLevelChangeEventArgs.CpuLevel.md) | The new CPU level. |
| [CpuLevelDelta](AdaptivePerformance.PerformanceLevelChangeEventArgs.CpuLevelDelta.md) | The difference in CPU levels 0 if the previous or new level equals Constants.UnknownPerformanceLevel. |
| [GpuLevel](AdaptivePerformance.PerformanceLevelChangeEventArgs.GpuLevel.md) | The new GPU level. |
| [GpuLevelDelta](AdaptivePerformance.PerformanceLevelChangeEventArgs.GpuLevelDelta.md) | The difference in GPU levels. 0 if either the previous or the new level equals Constants.UnknownPerformanceLevel. |
| [ManualOverride](AdaptivePerformance.PerformanceLevelChangeEventArgs.ManualOverride.md) | True if the change was caused by manual adjustments to IDevicePerformanceControl.CpuLevel or IDevicePerformanceControl.GpuLevel during automatic mode, false otherwise. |
| [PerformanceControlMode](AdaptivePerformance.PerformanceLevelChangeEventArgs.PerformanceControlMode.md) | The current PerformanceControlMode. See IDevicePerformanceControl.PerformanceControlMode. |
