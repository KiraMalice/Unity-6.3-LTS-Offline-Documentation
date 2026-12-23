---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertexAttributeDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertexAttributeDimension.html"
source_sha256: 9cfc3e163494ce9d4ce76ca08c5ff7c193892af06c8215001deac19f2d71ec19
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertexAttributeDimension

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int GetVertexAttributeDimension(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | The vertex attribute to get the dimension of. |

### Returns

**int**
Returns the dimension of the vertex attribute. Returns 0 if the vertex attribute is not present.

### Description

Gets the dimension of a given vertex attribute in the `MeshData`.

Most vertex attributes have a standard data layout. For example, a normal is a 3-component vector. Some vertex attributes (usually texture coordinates) have more than one possible data layout. For example, [SetUVs](Mesh.SetUVs.md) accepts either 2 dimensional, 3 dimensional or 4 dimensional texture coordinates. You can use this function to query the layout of a given vertex attribute.
Additional resources: [HasVertexAttribute](Mesh.MeshData.HasVertexAttribute.md), [GetVertexAttributeFormat](Mesh.MeshData.GetVertexAttributeFormat.md).
