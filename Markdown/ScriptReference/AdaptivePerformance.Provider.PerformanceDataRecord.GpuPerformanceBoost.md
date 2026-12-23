---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuPerformanceBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.GpuPerformanceBoost.html"
source_sha256: b86cd2f3cdcb51ed8d1d2eaeec14eaf149d630fe8109d1528a72c6f2cdd64727
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).GpuPerformanceBoost

## Declaration

```csharp
public bool GpuPerformanceBoost;
```

### Description

The currently active GPU boost state. This is typically true if previously enabled with [IDevicePerformanceLevelControl.EnableGpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableGpuBoost.md) once the boost is successfully applied.
Adaptive Performance might also change this level on its own. This typically happens when the device is thermal throttling or when [IDevicePerformanceLevelControl.EnableGpuBoost](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableGpuBoost.md) fails.
Once the GPU boost is enabled it is active until you receive a callback that it is disabled.
GPU boost level has changed when [Feature.GpuPerformanceBoost](AdaptivePerformance.Provider.Feature.GpuPerformanceBoost.md) bit is set in ChangeFlags.
