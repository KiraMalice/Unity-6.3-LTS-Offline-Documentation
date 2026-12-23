---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.GetActiveComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.GetActiveComponent.html"
source_sha256: 6d2a768fb4f52c7d1988d1d4cdbc6be0d18ce684519c6856d4f30a6aea232efb
---

# [BuildProfile](Build.Profile.BuildProfile.md).GetActiveComponent

## Declaration

```csharp
public static T GetActiveComponent();
```

### Returns

**T**
Settings component type to fetch. Expects a [ScriptableObject](ScriptableObject.md) implementation or [PlayerSettings](PlayerSettings.md).

### Description

Returns a component of type `T` from the active build profile. For [PlayerSettings](PlayerSettings.md), returns the global fallback if no [PlayerSettings](PlayerSettings.md) component is found. Returns null if the component isn't available.

**Note**: This function is restricted to [ScriptableObject](ScriptableObject.md) types or [PlayerSettings](PlayerSettings.md).
