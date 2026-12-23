---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuPerformanceBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.CpuPerformanceBoost.html"
source_sha256: e8d53f26ac774a18bbc77b523565d151fad69b708235f48c96fbca282897ee31
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).CpuPerformanceBoost

## Declaration

```csharp
public bool CpuPerformanceBoost;
```

### Description

The currently active CPU boost state. This is typically true if previously enabled with [IDevicePerformanceLevelControl.EnableCpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableCpuBoost.md) once the boost is successfully applied.
Adaptive Performance might also change this level on its own. This typically happens when the device is thermal throttling or when [IDevicePerformanceLevelControl.EnableCpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableCpuBoost.md) fails.
Once the CPU boost is enabled it is active until you receive a callback that it is disabled.
CPU boost level has changed when [Feature.CpuPerformanceBoost](AdaptivePerformance.Provider.Feature.CpuPerformanceBoost.md) bit is set in ChangeFlags.
