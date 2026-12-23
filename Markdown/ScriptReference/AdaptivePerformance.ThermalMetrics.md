---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.ThermalMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.ThermalMetrics.html"
source_sha256: 9ccecc387dff2a0e880339d661e36c731e890d07bbd3925b8c7c84638c3213de
---

# ThermalMetrics

struct in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

ThermalMetrics stores the thermal state as TemperatureLevel, TemperatureTrend, and [WarningLevel](AdaptivePerformance.WarningLevel.md).

### Properties

| Property | Description |
| --- | --- |
| [TemperatureLevel](AdaptivePerformance.ThermalMetrics.TemperatureLevel.md) | Current normalized temperature level in the range of [0, 1]. A value of 0 means standard operation temperature and that the device is not in a throttling state. A value of 1 means that the device has reached maximum temperature and is either going into or is already in throttling state. |
| [TemperatureTrend](AdaptivePerformance.ThermalMetrics.TemperatureTrend.md) | Current normalized temperature trend in the range of [-1, 1]. A value of 1 describes a rapid increase in temperature. A value of 0 describes a constant temperature. A value of -1 describes a rapid decrease in temperature. Note: It takes at least 10s until the temperature trend can start reflecting any changes. |
| [WarningLevel](AdaptivePerformance.ThermalMetrics.WarningLevel.md) | Current thermal warning level. |
