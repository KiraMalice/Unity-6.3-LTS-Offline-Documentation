---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceScaler.ApplyDefaultSetting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceScaler.ApplyDefaultSetting.html"
source_sha256: 025b9518c5218adfe6264d5982ee9c1053aa6a308845ba007fe2afff93c31be4
---

# [AdaptivePerformanceScaler](AdaptivePerformance.AdaptivePerformanceScaler.md).ApplyDefaultSetting

## Declaration

```csharp
public void ApplyDefaultSetting(AdaptivePerformance.AdaptivePerformanceScalerSettingsBase defaultSetting);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultSetting | The settings to apply to the scaler. |

### Description

Any scaler with settings in [IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md) needs to call this method and provide the scaler specific setting. Unity uses the setting arguments in the base-scaler as the default settings.
This is also used by Scaler Profiles to apply their Settings.
