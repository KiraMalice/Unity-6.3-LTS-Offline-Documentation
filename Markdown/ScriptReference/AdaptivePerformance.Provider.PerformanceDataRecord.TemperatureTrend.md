---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.TemperatureTrend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.TemperatureTrend.html"
source_sha256: c8f40f6c4652b6ba4291dbdc5989939fc7d7af51d30e0715f31582edec4895e3
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).TemperatureTrend

## Declaration

```csharp
public float TemperatureTrend;
```

### Description

The current temperature trend in the range of [-1.0, 1.0] that is a metric of temperature change over time.
The temperature trend is constant at 0.0 in case the feature is not supported.
The temperature trend has changed when [Feature.TemperatureTrend](AdaptivePerformance.Provider.Feature.TemperatureTrend.md) bit is set in ChangeFlags.
