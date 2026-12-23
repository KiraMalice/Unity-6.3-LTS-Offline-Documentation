---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceProfilerStats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceProfilerStats.html"
source_sha256: 1743a3adaa5e307e532057ec50f82dc1538e6a067cc95224f17afeea29cf1a88
---

# AdaptivePerformanceProfilerStats

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Profiler Stats reporting helper class. Stores all adaptive performance markers and helper functions.

### Static Properties

| Property | Description |
| --- | --- |
| [AdaptivePerformanceProfilerCategory](AdaptivePerformance.AdaptivePerformanceProfilerStats.AdaptivePerformanceProfilerCategory.md) | Profiler Category is set to scripts for Adaptive Performance. |
| [AvgCPUMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.AvgCPUMarker.md) | Profiler counter to report cpu average frametime. |
| [AvgFrametimeMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.AvgFrametimeMarker.md) | Profiler counter to report average frametime. |
| [AvgGPUMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.AvgGPUMarker.md) | Profiler counter to report gpu average frametime. |
| [BottleneckMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.BottleneckMarker.md) | Profiler counter to report the bottleneck. |
| [CurrentCPULevelMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.CurrentCPULevelMarker.md) | Profiler counter to report cpu performance level. |
| [CurrentCPUMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.CurrentCPUMarker.md) | Profiler counter to report cpu frametime. |
| [CurrentFrametimeMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.CurrentFrametimeMarker.md) | Profiler counter to report frametime. |
| [CurrentGPULevelMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.CurrentGPULevelMarker.md) | Profiler counter to report gpu performance level. |
| [CurrentGPUMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.CurrentGPUMarker.md) | Profiler counter to report gpu frametime. |
| [kAdaptivePerformanceProfilerModuleGuid](AdaptivePerformance.AdaptivePerformanceProfilerStats-kAdaptivePerformanceProfilerModuleGuid.md) | GUID for the Adaptive Performance Profile Module definition. |
| [kScalerDataTag](AdaptivePerformance.AdaptivePerformanceProfilerStats-kScalerDataTag.md) | The Scaler data tag defines a tag for the scalers to send them via the emit frame data function. |
| [PerformanceModeMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.PerformanceModeMarker.md) | Profiler counter to report the performance mode. |
| [TemperatureLevelMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.TemperatureLevelMarker.md) | Profiler counter to report the temperature level. |
| [TemperatureTrendMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.TemperatureTrendMarker.md) | Profiler counter to report the temperature trend. |
| [WarningLevelMarker](AdaptivePerformance.AdaptivePerformanceProfilerStats.WarningLevelMarker.md) | Profiler counter to report the thermal warning level. |

### Static Methods

| Method | Description |
| --- | --- |
| [EmitScalerDataToProfilerStream](AdaptivePerformance.AdaptivePerformanceProfilerStats.EmitScalerDataToProfilerStream.md) | Adaptive Performance sends scaler data to the profiler each frame. It is collected from multiple places with this method and flushed once with FlushScalerDataToProfilerStream. |
| [FlushScalerDataToProfilerStream](AdaptivePerformance.AdaptivePerformanceProfilerStats.FlushScalerDataToProfilerStream.md) | Flushes the Adaptive Performance scaler data for this frame. Used in conjunction with EmitScalerDataToProfilerStream. |
