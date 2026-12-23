---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.ThermalMetrics.TemperatureLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.ThermalMetrics.TemperatureLevel.html"
source_sha256: 609a17a85e1c474ec8dacf732a3e3ee76d3acb3508958804ba5863c3b4fe9e8f
---

# [ThermalMetrics](AdaptivePerformance.ThermalMetrics.md).TemperatureLevel

## Declaration

```csharp
public float TemperatureLevel;
```

### Description

Current normalized temperature level in the range of [0, 1].
A value of 0 means standard operation temperature and that the device is not in a throttling state.
A value of 1 means that the device has reached maximum temperature and is either going into or is already in throttling state.
