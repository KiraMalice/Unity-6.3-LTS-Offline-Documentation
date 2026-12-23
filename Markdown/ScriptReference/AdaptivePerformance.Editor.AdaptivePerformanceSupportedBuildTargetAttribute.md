---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute.html"
source_sha256: 7b16855f840acba611973b0d2cf553a017f43a47416cb51cb1c45b9ace1c5e44
---

# AdaptivePerformanceSupportedBuildTargetAttribute

class in
UnityEditor.AdaptivePerformance.Editor

## Declaration

```csharp

```

### Description

Build attribute to identify which platforms a loader supports.

### Properties

| Property | Description |
| --- | --- |
| [buildTargetGroup](AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute-buildTargetGroup.md) | String representation of UnityEditor.Build.BuildTargetGroup. |
| [buildTargets](AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute-buildTargets.md) | Array of BuildTargets, each of which is the representation of UnityEditor.Build.BuildTarget aligned with buildTargetGroup. Currently only advisory. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AdaptivePerformanceSupportedBuildTargetAttribute](AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute-ctor.md) | Constructor for attribute. We assume that all build targets for this group will be supported. |
