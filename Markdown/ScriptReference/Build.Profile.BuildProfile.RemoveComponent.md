---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.RemoveComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.RemoveComponent.html"
source_sha256: ab290425bb88e100a554d84ba84389b9ed9cb22bd61f36a7e66b8e29c6c32da0
---

# [BuildProfile](Build.Profile.BuildProfile.md).RemoveComponent

## Declaration

```csharp
public void RemoveComponent();
```

## Declaration

```csharp
public void RemoveComponent(T objectToRemove);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToRemove | Specific instance to remove. Must already be part of the current profile. |

### Description

Removes a component of type `T` from a given build profile.

**Note**: This function is restricted to [ScriptableObject](ScriptableObject.md) types and cannot be used for all settings visible in the **Build Profiles** window. To remove built-in settings such as [PlayerSettings](PlayerSettings.md), [GraphicsSettings](Rendering.GraphicsSettings.md), and [QualitySettings](QualitySettings.md), use the **Build Profiles** window.
