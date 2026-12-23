---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.AdaptivePerformanceGeneralSettingsForBuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.AdaptivePerformanceGeneralSettingsForBuildTarget.html"
source_sha256: 3923d6bccc7fc507b302a699ff27685a9bb8de6204d8ba06a996b2c48cdedfce
---

# [AdaptivePerformanceGeneralSettingsPerBuildTarget](AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.md).AdaptivePerformanceGeneralSettingsForBuildTarget

## Declaration

```csharp
public static AdaptivePerformance.AdaptivePerformanceGeneralSettings AdaptivePerformanceGeneralSettingsForBuildTarget(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | An enum that specifies which platform group this build is for. |

### Returns

**AdaptivePerformanceGeneralSettings**
The instance of [AdaptivePerformanceGeneralSettings](AdaptivePerformance.AdaptivePerformanceGeneralSettings.md) assigned to the key, or null if no instance is assigned.

### Description

Given a build target, get the general settings container assigned to it.
