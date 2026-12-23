---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetIndexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetIndexBuffer.html"
source_sha256: f488342050e579bafda0e37e400ef709bba2563da0b172b32e49a65e0bef552d
---

# [Mesh](Mesh.md).GetIndexBuffer

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetIndexBuffer();
```

### Returns

**GraphicsBuffer**
The mesh index buffer as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) to the GPU index buffer.

Most of the `Mesh` methods work on a CPU copy of the mesh data, which Unity then uploads to the GPU. For
example, [SetIndexBufferData](Mesh.SetIndexBufferData.md) modifies CPU copy of the data, and [UploadMeshData](Mesh.UploadMeshData.md) sends the CPU copy of the data to the GPU.  
  
You can access the GPU copy of the index buffer directly using `GetIndexBuffer`. This allows more direct manipulation of the mesh index data on the GPU, which can potentially improve performance. However, any modifications that you make to the index data this way will not be reflected in the CPU copy of the mesh data.  
  
You can also use this method to make the index buffer available for reading or writing in a [ComputeShader](ComputeShader.md). To do that, first request an appropriate buffer binding target via [indexBufferTarget](Mesh-indexBufferTarget.md), then get the mesh data using `GetIndexBuffer`, and then set it up as a parameter for your shaders using ComputeBuffer.SetBuffer, [Material.SetBuffer](Material.SetBuffer.md) and similar methods.  
  
If you modify the CPU copy of the data, this can cause the GPU index buffer to be re-created; in that case, you must call `GetIndexBuffer` again.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Mesh mesh;
    public ComputeShader computeShader;
    void Start()
    {
        // Mark the index buffer as needing "Raw"
        // (ByteAddressBuffer, RWByteAddressBuffer in HLSL shaders)
        // access.
        mesh.indexBufferTarget |= GraphicsBuffer.Target.Raw;
        // Get the index buffer of the Mesh, and set it up
        // as a buffer parameter to a compute shader.
        var indexBuffer = mesh.GetIndexBuffer();
        computeShader.SetBuffer(0, "MeshIndexBuffer", indexBuffer);
        indexBuffer.Dispose();
    }
}
```

Additional resources: [GetVertexBuffer](Mesh.GetVertexBuffer.md), [indexBufferTarget](Mesh-indexBufferTarget.md).
