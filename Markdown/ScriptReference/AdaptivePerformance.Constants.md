---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Constants.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Constants.html"
source_sha256: 425644b373d56ec7276598f76e5d6bede1e45aeab96121224368834580136e3d
---

# Constants

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Constants used by Adaptive Performance.

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultAverageFrameCount](AdaptivePerformance.Constants.DefaultAverageFrameCount.md) | The number of past frames that are considered to calculate average frame times. |
| [MaxTemperatureLevel](AdaptivePerformance.Constants.MaxTemperatureLevel.md) | The maximum temperature level. See ThermalMetrics.TemperatureLevel. |
| [MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md) | The minimum CPU level. Used by IDevicePerformanceControl.CpuLevel and PerformanceMetrics.CurrentCpuLevel. |
| [MinGpuPerformanceLevel](AdaptivePerformance.Constants.MinGpuPerformanceLevel.md) | The minimum GPU level. Used by IDevicePerformanceControl.GpuLevel and PerformanceMetrics.CurrentGpuLevel. |
| [MinTemperatureLevel](AdaptivePerformance.Constants.MinTemperatureLevel.md) | The minimum temperature level. See ThermalMetrics.TemperatureLevel. |
| [UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) | UnknownPerformanceLevel is the value of IDevicePerformanceControl.GpuLevel, PerformanceMetrics.CurrentGpuLevel, IDevicePerformanceControl.CpuLevel, and PerformanceMetrics.CurrentCpuLevel if the current performance level is unknown. This can happen when AdaptivePerformance is not supported or when the device is in throttling state (see WarningLevel.Throttling). |
