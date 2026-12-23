---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetColors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetColors.html"
source_sha256: 0559d5393275e0ecc0bf6702b7029c1e1b363266fcfbf73abbc5da60521fb064
---

# [Mesh](Mesh.md).GetColors

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetColors(List<Color> colors);
```

## Declaration

```csharp
public void GetColors(List<Color32> colors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | A list of vertex colors to populate. |

### Description

Gets the vertex colors of the Mesh.

The color at each index corresponds to the vertex with the same index.  
  
Use this method instead of [colors](Mesh-colors.md) or [colors32](Mesh-colors32.md) if you control the life cycle of the list passed in and you want to avoid allocating a new array with every access.  
  
Additional resources: [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md) function.
