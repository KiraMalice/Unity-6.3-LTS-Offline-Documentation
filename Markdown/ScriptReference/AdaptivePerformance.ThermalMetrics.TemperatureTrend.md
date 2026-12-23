---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.ThermalMetrics.TemperatureTrend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.ThermalMetrics.TemperatureTrend.html"
source_sha256: 9a2019cea58884ecc81bc1a9b1a9d62a903cd8b162910b90e07be019d9dcb032
---

# [ThermalMetrics](AdaptivePerformance.ThermalMetrics.md).TemperatureTrend

## Declaration

```csharp
public float TemperatureTrend;
```

### Description

Current normalized temperature trend in the range of [-1, 1].
A value of 1 describes a rapid increase in temperature.
A value of 0 describes a constant temperature.
A value of -1 describes a rapid decrease in temperature.
**Note:** It takes at least 10s until the temperature trend can start reflecting any changes.
