---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertexBuffer.html"
source_sha256: 28c6fc2538d222f1035337ff2aaf439ae98d13bc726d72b902a7907b27199a53
---

# [Mesh](Mesh.md).GetVertexBuffer

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetVertexBuffer(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Vertex data stream index to get the buffer for. |

### Returns

**GraphicsBuffer**
The mesh vertex buffer as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) that provides direct acces to the GPU vertex buffer.

Most of the `Mesh` methods work on a CPU copy of the mesh data, which Unity then uploads to the GPU. For
example, [SetIndexBufferData](Mesh.SetIndexBufferData.md) modifies CPU copy of the data, and [UploadMeshData](Mesh.UploadMeshData.md) sends the CPU copy of the data to the GPU.  
  
You can access the GPU copy of the vertex buffer directly using `GetVertexBuffer`. This allows more direct manipulation of the mesh index data on the GPU, which can potentially improve performance. However, any modifications that you make to the index data this way will not be reflected in the CPU copy of the mesh data.  
  
You can also use this method to make the vertex buffer available for reading or writing in a [ComputeShader](ComputeShader.md). To do that, first request an appropriate buffer binding target via [vertexBufferTarget](Mesh-vertexBufferTarget.md), then get the mesh data using `GetVertexBuffer`, and then set it up as a parameter for your shaders using ComputeBuffer.SetBuffer, [Material.SetBuffer](Material.SetBuffer.md) and similar methods.  
  
[GetVertexBufferStride](Mesh.GetVertexBufferStride.md), [GetVertexAttributeOffset](Mesh.GetVertexAttributeOffset.md) and related methods can be used to query the exact mesh
vertex data layout and format, so that the compute shader can access it properly.  
  
If you modify the CPU copy of the data, this can cause the GPU vertex buffers to be re-created; in that case, you must call `GetVertexBuffer` again.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Mesh mesh;
    public ComputeShader computeShader;
    void Start()
    {
        // Mark the vertex buffer as needing "Raw"
        // (ByteAddressBuffer, RWByteAddressBuffer in HLSL shaders)
        // access.
        mesh.vertexBufferTarget |= GraphicsBuffer.Target.Raw;
        // Get the vertex buffer of the Mesh, and set it up
        // as a buffer parameter to a compute shader.
        var vertexBuffer = mesh.GetVertexBuffer(0);
        computeShader.SetBuffer(0, "MeshVertexBuffer", vertexBuffer);
        vertexBuffer.Dispose();
    }
}
```

Additional resources: [GetIndexBuffer](Mesh.GetIndexBuffer.md), [vertexBufferTarget](Mesh-vertexBufferTarget.md).
