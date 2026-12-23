---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertexAttributeFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertexAttributeFormat.html"
source_sha256: 4ee4c5524184ac4296dd0a24db28231a7f96ebadd99cc5fe9ff19be0b2969a70
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertexAttributeFormat

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Rendering.VertexAttributeFormat GetVertexAttributeFormat(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | The vertex attribute to check the format of. |

### Returns

**VertexAttributeFormat**
Returns the format of the given vertex attribute.

### Description

Gets the format of a given vertex attribute in the `MeshData`.

Most vertex attributes have a standard data format. For example, a position is a [Vector3](Vector3.md). Some vertex attributes have more than one possible data format. For example, [Mesh.colors32](Mesh-colors32.md) and [Mesh.colors](Mesh-colors.md) are different formats for vertex colors.
Use this function to query the format of a given vertex attribute.
Additional resources: [Mesh.GetVertexAttributeFormat](Mesh.GetVertexAttributeFormat.md), [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [GetVertexAttributeDimension](Mesh.MeshData.GetVertexAttributeDimension.md).
