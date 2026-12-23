---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.CreateComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.CreateComponent.html"
source_sha256: 7ce0ad743073a5d1c31bbe8d2e684d993834942d53d0bf609d33008f0c759a47
---

# [BuildProfile](Build.Profile.BuildProfile.md).CreateComponent

## Declaration

```csharp
public T CreateComponent();
```

### Returns

**T**
[ScriptableObject](ScriptableObject.md) type to instantiate.

### Description

Creates a new instance of a given scriptable object and adds it as a sub-asset to the build profile. Only one instance per type can be embedded within a build profile.

**Note**: This function is restricted to [ScriptableObject](ScriptableObject.md) types and cannot be used for all settings visible in the **Build Profiles** window. To create built-in settings such as [PlayerSettings](PlayerSettings.md), [GraphicsSettings](Rendering.GraphicsSettings.md), and [QualitySettings](QualitySettings.md), use the **Build Profiles** window.
