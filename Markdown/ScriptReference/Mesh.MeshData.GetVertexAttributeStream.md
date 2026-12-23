---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertexAttributeStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertexAttributeStream.html"
source_sha256: 90d34a3e1266864920f7ecc7810e3feb75ba9c9c7e494eab979c57b0f69d7ebf
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertexAttributeStream

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int GetVertexAttributeStream(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | The vertex data attribute to check for. |

### Returns

**int**
Stream index of the data attribute, or -1 if it is not present.

### Description

Get the vertex buffer stream index of a specific vertex data attribute on this `MeshData`.

Meshes usually use a single vertex buffer stream, but it is possible to set up a vertex layout where attributes
use different vertex buffers (see [SetVertexBufferParams](Mesh.MeshData.SetVertexBufferParams.md)). When you use such a layout, use this function to query which vertex buffer stream a given attribute is part of.  
  
Note that this function returns the index of the stream, without specifying where the attribute is within the stream. To identify the location of a given attribute in the stream, use [GetVertexAttributeOffset](Mesh.MeshData.GetVertexAttributeOffset.md).  
  
Additional resources: [GetVertexAttributeOffset](Mesh.MeshData.GetVertexAttributeOffset.md), [vertexBufferCount](Mesh.MeshData-vertexBufferCount.md), [GetVertexBufferStride](Mesh.MeshData.GetVertexBufferStride.md), [Mesh.GetVertexAttributeStream](Mesh.GetVertexAttributeStream.md).
