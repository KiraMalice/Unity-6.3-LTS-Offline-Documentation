---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetTangents.html"
source_sha256: 351b9fea68f6ff44f1216f855652c362ecffd8bb364813286921d45bb5d01873
---

# [Mesh.MeshData](Mesh.MeshData.md).GetTangents

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetTangents(NativeArray<Vector4> outTangents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outTangents | The destination vertex tangents array. |

### Description

Populates an array with the vertex tangents from the `MeshData`.

The destination array must have at least [vertexCount](Mesh.MeshData-vertexCount.md) elements. The tangent at each index corresponds to the vertex with the same index.
Vertex tangent data will be converted into [Vector4](Vector4.md) format if needed.
Additional resources: [Mesh.GetTangents](Mesh.GetTangents.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
