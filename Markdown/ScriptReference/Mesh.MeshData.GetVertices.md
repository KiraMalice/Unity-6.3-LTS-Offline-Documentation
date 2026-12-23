---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertices.html"
source_sha256: c3240cc167e2e6b60ab2789a9bd7823acca1aab7ec9cce233578de1410b35e9b
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetVertices(NativeArray<Vector3> outVertices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outVertices | The destination vertex positions array. |

### Description

Populates an array with the vertex positions from the `MeshData`.

The destination array must have at least [vertexCount](Mesh.MeshData-vertexCount.md) elements.
Unity will convert vertex position data into [Vector3](Vector3.md) format if needed.
Additional resources: [Mesh.GetVertices](Mesh.GetVertices.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
