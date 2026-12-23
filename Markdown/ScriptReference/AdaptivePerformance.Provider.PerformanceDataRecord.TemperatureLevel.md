---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.TemperatureLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.TemperatureLevel.html"
source_sha256: f1384dc72b9d58abf406256a19958405dc61148bdae5f122aff5a74fa2f98948
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).TemperatureLevel

## Declaration

```csharp
public float TemperatureLevel;
```

### Description

The current normalized temperature level in the range of [0.0, 1.0], or -1.0 when not supported or not available right now.
A level of 1.0 means that the device is thermal throttling.
The temperature level has changed when the [Feature.TemperatureLevel](AdaptivePerformance.Provider.Feature.TemperatureLevel.md) bit is set in ChangeFlags.
