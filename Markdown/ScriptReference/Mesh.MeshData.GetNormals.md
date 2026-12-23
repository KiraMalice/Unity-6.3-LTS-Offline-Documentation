---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetNormals.html"
source_sha256: 4d020d27f0dddeb305d6ec5d41f9512949cc5962568dd8b405d18bcd862b2cc2
---

# [Mesh.MeshData](Mesh.MeshData.md).GetNormals

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetNormals(NativeArray<Vector3> outNormals);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outNormals | The destination vertex normals array. |

### Description

Populates an array with the vertex normals from the `MeshData`.

The destination array must have at least [vertexCount](Mesh.MeshData-vertexCount.md) elements. The normal at each index corresponds to the vertex with the same index.
Vertex normal data will be converted into [Vector3](Vector3.md) format if needed.
Additional resources: [Mesh.GetNormals](Mesh.GetNormals.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
