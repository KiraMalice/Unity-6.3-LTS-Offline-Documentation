---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.WarningLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.WarningLevel.html"
source_sha256: 2febef92330c5c097e2495f7135b756ba4dbeb6b00efef58adf2a5415d3d4f0c
---

# WarningLevel

enumeration

## Declaration

```csharp

```

### Description

Warning levels are used in the [ThermalMetrics](AdaptivePerformance.ThermalMetrics.md) and describe the thermal status of the device. There are three possible statuses.

### Properties

| Property | Description |
| --- | --- |
| [NoWarning](AdaptivePerformance.WarningLevel.NoWarning.md) | No warning is the normal warning level during standard thermal state. |
| [ThrottlingImminent](AdaptivePerformance.WarningLevel.ThrottlingImminent.md) | If throttling is imminent, the application should perform adjustments to avoid thermal throttling. |
| [Throttling](AdaptivePerformance.WarningLevel.Throttling.md) | If the application is in the throttling state, it should make adjustments to go back to normal temperature levels. |
