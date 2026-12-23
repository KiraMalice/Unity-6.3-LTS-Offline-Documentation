---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.IsChildOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.IsChildOf.html"
source_sha256: e63d83ab0c861b816bc703a775f3b01cfa02b848ff500482b0e5258c8fd43fa3
---

# [Material](Material.md).IsChildOf

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool IsChildOf(Material ancestor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ancestor | The specific ancestor to find in the hierarchy. |

### Returns

**bool**
True if the given material is an ancestor of this Material.

### Description

Returns True if the given material is an ancestor of this Material.

This method is Editor-only.  
  
Additional resources: [Material.parent](Material-parent.md).
