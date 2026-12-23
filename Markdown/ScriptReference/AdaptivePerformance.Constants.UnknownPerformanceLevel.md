---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Constants.UnknownPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Constants.UnknownPerformanceLevel.html"
source_sha256: 426f65c0f00ff394671e870d28fc4b396fcbf68089c0d4d139188534b32e0b2f
---

# [Constants](AdaptivePerformance.Constants.md).UnknownPerformanceLevel

## Declaration

```csharp
public static int UnknownPerformanceLevel;
```

### Description

UnknownPerformanceLevel is the value of [IDevicePerformanceControl.GpuLevel](AdaptivePerformance.IDevicePerformanceControl.GpuLevel.md), [PerformanceMetrics.CurrentGpuLevel](AdaptivePerformance.PerformanceMetrics.CurrentGpuLevel.md),
[IDevicePerformanceControl.CpuLevel](AdaptivePerformance.IDevicePerformanceControl.CpuLevel.md), and [PerformanceMetrics.CurrentCpuLevel](AdaptivePerformance.PerformanceMetrics.CurrentCpuLevel.md) if the current performance level is unknown.
This can happen when AdaptivePerformance is not supported or when the device is in throttling state (see [WarningLevel.Throttling](AdaptivePerformance.WarningLevel.Throttling.md)).
