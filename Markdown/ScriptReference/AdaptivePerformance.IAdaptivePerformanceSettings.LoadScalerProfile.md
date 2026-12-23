---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings.LoadScalerProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformanceSettings.LoadScalerProfile.html"
source_sha256: aaec01e3016f5b9692feeae27465d1c1f69fe6c37b9ee56c1204ab9a23c4ae7d
---

# [IAdaptivePerformanceSettings](AdaptivePerformance.IAdaptivePerformanceSettings.md).LoadScalerProfile

## Declaration

```csharp
public void LoadScalerProfile(string scalerProfileName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scalerProfileName | Supply the name of the scaler. You can query a list of available scaler profiles via [IAdaptivePerformanceSettings.GetAvailableScalerProfiles](AdaptivePerformance.IAdaptivePerformanceSettings.GetAvailableScalerProfiles.md). |

### Description

Load a scaler profile from the settings. Unity update the values of all scalers in the profile to new ones.
This is a heavy operation using reflection and should not be used per frame and only in load operations as it causes hitching and possible screen artifacts depending on which scalers are used in a scene.
