---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetTexturePropertyNameIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetTexturePropertyNameIDs.html"
source_sha256: a77d7e350ef0555fbcb27be14bc61d901dd8865cc67ea6936336e7124777a556
---

# [Material](Material.md).GetTexturePropertyNameIDs

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int[] GetTexturePropertyNameIDs();
```

## Declaration

```csharp
public void GetTexturePropertyNameIDs(List<int> outNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outNames | IDs of all texture properties exposed on this material. |

### Returns

**int[]**
IDs of all texture properties exposed on this material.

### Description

Return the name IDs of all texture properties exposed on this material.
