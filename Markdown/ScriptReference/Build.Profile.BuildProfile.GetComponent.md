---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Profile.BuildProfile.GetComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Profile.BuildProfile.GetComponent.html"
source_sha256: bcb99ef686d8a5bcd035009d8c0f6a2b1f877f79c6278b5c372e3574a9932519
---

# [BuildProfile](Build.Profile.BuildProfile.md).GetComponent

## Declaration

```csharp
public T GetComponent();
```

### Returns

**T**
Settings component type to fetch. Expects a [ScriptableObject](ScriptableObject.md) implementation or [PlayerSettings](PlayerSettings.md).

### Description

Returns a component of type `T`. For [PlayerSettings](PlayerSettings.md), returns the global fallback if no [PlayerSettings](PlayerSettings.md) component is found. Returns null if the component isn't available.

**Note**: This function is restricted to [ScriptableObject](ScriptableObject.md) types or [PlayerSettings](PlayerSettings.md).
