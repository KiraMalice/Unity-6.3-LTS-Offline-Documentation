---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.SettingsForBuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.SettingsForBuildTarget.html"
source_sha256: 76e8fa12c3c0288a5019e5ca0d81f1caa8aa7950720855786dfa86842e8d7ecd
---

# [AdaptivePerformanceGeneralSettingsPerBuildTarget](AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.md).SettingsForBuildTarget

## Declaration

```csharp
public AdaptivePerformance.AdaptivePerformanceGeneralSettings SettingsForBuildTarget(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | An enum that specifies which platform group this build is for. |

### Returns

**AdaptivePerformanceGeneralSettings**
The instance of [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md) assigned to the key, or null if no instance is assigned.

### Description

Get specific settings for a given build target.
