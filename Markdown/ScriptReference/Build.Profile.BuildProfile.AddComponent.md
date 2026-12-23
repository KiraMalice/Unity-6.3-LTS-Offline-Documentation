---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.AddComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.AddComponent.html"
source_sha256: 02fa2cc082adc0119491886f97635836beb3045cb17ea1571bd9f862003a9da8
---

# [BuildProfile](Build.Profile.BuildProfile.md).AddComponent

## Declaration

```csharp
public void AddComponent(T objectToAdd);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToAdd | [ScriptableObject](ScriptableObject.md) instance to add. |

### Description

Adds a ScriptableObject to the build profile as a sub-asset. Only one instance per type can be embedded within a build profile.

**Note**: This function is restricted to [ScriptableObject](ScriptableObject.md) types and cannot be used for all settings visible in the **Build Profiles** window. To add built-in settings such as [PlayerSettings](PlayerSettings.md), [GraphicsSettings](Rendering.GraphicsSettings.md), and [QualitySettings](QualitySettings.md), use the **Build Profiles** window.
