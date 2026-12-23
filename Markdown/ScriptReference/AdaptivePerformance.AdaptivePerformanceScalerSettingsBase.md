---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceScalerSettingsBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceScalerSettingsBase.html"
source_sha256: 69c3c006b3bb8e4dfcb90e18ada4da77b81612c37c8b952322ea02546deadc85
---

# AdaptivePerformanceScalerSettingsBase

class in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

Settings of indexer system.

### Properties

| Property | Description |
| --- | --- |
| [enabled](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-enabled.md) | Returns true if Indexer was active, false otherwise. |
| [maxBound](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-maxBound.md) | Maximum value for the scale boundary. |
| [maxLevel](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-maxLevel.md) | Maximum level for the scaler. This is tied to the implementation of the scaler to divide the levels into concrete steps. |
| [minBound](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-minBound.md) | Minimum value for the scale boundary. |
| [name](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-name.md) | Returns the name of the scaler. |
| [scale](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-scale.md) | Scale to control the quality impact for the scaler. No quality change when 1, improved quality when bigger 1, and lowered quality when smaller 1. |
| [target](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-target.md) | Application bottleneck that the scaler targets. The target selected has the most impact on the quality control of this scaler. |
| [visualImpact](AdaptivePerformance.AdaptivePerformanceScalerSettingsBase-visualImpact.md) | Visual impact the scaler has on the application. The higher the value, the more impact the scaler has on the visuals. |
