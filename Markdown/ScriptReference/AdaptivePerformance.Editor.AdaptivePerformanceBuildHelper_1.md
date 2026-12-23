---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.html"
source_sha256: 3380e25510834c7a53c01084d499723b51655dea9bec4d50655edfddd13eb9ea
---

# AdaptivePerformanceBuildHelper<T0>

class in
UnityEditor.AdaptivePerformance.Editor

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md), [IPostprocessBuildWithReport](Build.IPostprocessBuildWithReport.md), [IPreprocessBuildWithReport](Build.IPreprocessBuildWithReport.md)

## Declaration

```csharp

```

### Description

Base abstract class that provides some common functionality for providers seeking to integrate with management assisted build.

### Properties

| Property | Description |
| --- | --- |
| [BuildSettingsKey](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.BuildSettingsKey.md) | Override of base IPreprocessBuildWithReport. |
| [callbackOrder](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1-callbackOrder.md) | Override of base IPreprocessBuildWithReport. |

### Public Methods

| Method | Description |
| --- | --- |
| [OnPostprocessBuild](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.OnPostprocessBuild.md) | Override of base IPostprocessBuildWithReport. |
| [OnPreprocessBuild](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.OnPreprocessBuild.md) | Override of base IPreprocessBuildWithReport. |
| [SettingsForBuildTargetGroup](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.SettingsForBuildTargetGroup.md) | Helper function to return current settings for a specific build target. |
