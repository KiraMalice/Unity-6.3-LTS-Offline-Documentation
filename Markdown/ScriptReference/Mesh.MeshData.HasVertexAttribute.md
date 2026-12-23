---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.HasVertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.HasVertexAttribute.html"
source_sha256: 775a42f04b3fbfc3bcd6d866cfd1743580e737266a349010654af95c52422b6e
---

# [Mesh.MeshData](Mesh.MeshData.md).HasVertexAttribute

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public bool HasVertexAttribute(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | The vertex attribute to check for. |

### Returns

**bool**
Returns true if the data attribute is present in the Mesh. Returns false if it is not.

### Description

Checks if a given vertex attribute exists in the `MeshData`.

Most Mesh vertex attributes are optional. For example, a Mesh might contain only vertex positions, normals, and one UV coordinate. Use this method to check whether a given vertex attribute is present in a Mesh.
Additional resources: [Mesh.HasVertexAttribute](Mesh.HasVertexAttribute.md), [GetVertexAttributeDimension](Mesh.MeshData.GetVertexAttributeDimension.md), [GetVertexAttributeFormat](Mesh.MeshData.GetVertexAttributeFormat.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
