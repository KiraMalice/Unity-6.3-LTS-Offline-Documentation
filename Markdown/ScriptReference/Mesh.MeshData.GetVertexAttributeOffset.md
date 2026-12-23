---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData.GetVertexAttributeOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData.GetVertexAttributeOffset.html"
source_sha256: 3b1e54f9a788b1e64d20b197177740b957772e7eecc0f80e3ecb59e28026117a
---

# [Mesh.MeshData](Mesh.MeshData.md).GetVertexAttributeOffset

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int GetVertexAttributeOffset(Rendering.VertexAttribute attr);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attr | The vertex data attribute to check for. |

### Returns

**int**
The byte offset within a stream of the data attribute, or -1 if it is not present.

### Description

Gets the offset within a vertex buffer stream of a given vertex data attribute on this `MeshData`.

This method returns the byte offset for a specific vertex attribute (like position, normal, or color) relative to the start of an individual vertex's data within the vertex buffer stream that contains that attribute.  
  
Unity allows flexible vertex data layouts where attributes can be interleaved in a single stream (typically stream 0) or separated across multiple streams using SetVertexBufferParams. This method automatically identifies which stream the specified `attr` resides in and calculates its byte offset from the beginning of a vertex element within that particular stream.  
  
Knowing this offset is useful when you need to directly access or interpret raw vertex buffer data, for instance, when working with the [MeshData](Mesh.MeshData.md) API or [GraphicsBuffer](GraphicsBuffer.md), as it allows you to pinpoint the start of the attribute's data within the correct buffer.  
  
If you need to know the specific index of the stream containing the attribute, use GetVertexAttributeStream. To get the total size (stride) of a single vertex within the attribute's stream, use GetVertexBufferStride, passing the stream index obtained from `GetVertexAttributeStream`.  
  
Additional resources: [GetVertexAttributeStream](Mesh.MeshData.GetVertexAttributeStream.md), [vertexBufferCount](Mesh.MeshData-vertexBufferCount.md), [GetVertexBufferStride](Mesh.MeshData.GetVertexBufferStride.md), [Mesh.GetVertexAttributeOffset](Mesh.GetVertexAttributeOffset.md).
