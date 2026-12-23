---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertexBufferStride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertexBufferStride.html"
source_sha256: bdffc1fb08626d263117933b579675c446bc6dd4f61fb31731ea8afb731399fe
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertexBufferStride

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int GetVertexBufferStride(int stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The vertex data stream index to check for. |

### Returns

**int**
Vertex data size in bytes in this stream, or zero if the stream is not present.

### Description

Get the vertex buffer stream stride in bytes.

Meshes usually use a single vertex buffer stream, but it is possible to set up a vertex layout where attributes
use different vertex buffers (see [SetVertexBufferParams](Mesh.MeshData.SetVertexBufferParams.md)). When you use such a layout, use this function to query the vertex data size in bytes within a given stream.  
  
Additional resources: [vertexBufferCount](Mesh.MeshData-vertexBufferCount.md), [GetVertexAttributeOffset](Mesh.MeshData.GetVertexAttributeOffset.md), [SetVertexBufferParams](Mesh.MeshData.SetVertexBufferParams.md), [Mesh.GetVertexBufferStride](Mesh.GetVertexBufferStride.md).
