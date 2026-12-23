---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.SetPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.SetPerformanceLevel.html"
source_sha256: 1c73e2f285fa14f8fb4a395fa7da531b6fd47700ddf1d76338899ff2167642cd
---

# [SimulatorAdaptivePerformanceSubsystem.SimulatorProvider](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.SimulatorProvider.md).SetPerformanceLevel

## Declaration

```csharp
public bool SetPerformanceLevel(ref int cpuLevel,
ref int gpuLevel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cpuLevel | The CPU performance level to request. |
| gpuLevel | The GPU performance level to request. |

### Returns

**bool**
Returns if the levels were successfully set.

### Description

Set the performance level for both the CPU and GPU.
