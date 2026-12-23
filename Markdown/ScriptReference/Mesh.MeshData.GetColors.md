---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetColors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetColors.html"
source_sha256: f7e305b4bcf6bdcd273ea620071144e9c99fd2225b29042f50160c2920de136a
---

# [Mesh.MeshData](Mesh.MeshData.md).GetColors

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetColors(NativeArray<Color> outColors);
```

## Declaration

```csharp
public void GetColors(NativeArray<Color32> outColors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outColors | The destination vertex colors array. |

### Description

Populates an array with the vertex colors from the `MeshData`.

The destination array must have at least [vertexCount](Mesh.MeshData-vertexCount.md) elements. The color at each index corresponds to the vertex with the same index.
Vertex color data will be converted into [Color](Color.md) or [Color32](Color32.md) format if needed.
Additional resources: [Mesh.GetColors](Mesh.GetColors.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
