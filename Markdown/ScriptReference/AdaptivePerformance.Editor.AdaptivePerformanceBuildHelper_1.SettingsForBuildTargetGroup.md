---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.SettingsForBuildTargetGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.SettingsForBuildTargetGroup.html"
source_sha256: 92f0f87ef8ee074fab0debb67e75cbfe5219ee981c14b863b5b3d951f46b7e6b
---

# [AdaptivePerformanceBuildHelper<T0>](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.md).SettingsForBuildTargetGroup

## Declaration

```csharp
public Object SettingsForBuildTargetGroup(BuildTargetGroup buildTargetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroup | An enum that specifies which platform group this build is for. |

### Returns

**Object**
A Unity object that represents the settings instance data for that build target, or null if not found.

### Description

Helper function to return current settings for a specific build target.
