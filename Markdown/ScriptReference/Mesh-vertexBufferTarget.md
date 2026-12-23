---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-vertexBufferTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-vertexBufferTarget.html"
source_sha256: 16310a028bc9634b339831320aad52d8038dcdd57f38b339cff8d77876f85429
---

# [Mesh](Mesh.md).vertexBufferTarget

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer.Target vertexBufferTarget;
```

### Description

The intended target usage of the Mesh GPU vertex buffer.

By default, Mesh vertex buffers have [GraphicsBuffer.Target.Vertex](GraphicsBuffer.Target.Vertex.md) usage target. If you want to access
the mesh vertex buffer from a compute shader, additional targets need to be requested, for example
[GraphicsBuffer.Target.Raw](GraphicsBuffer.Target.Raw.md).  
  
When setting this property to a new value, Unity destroys the existing buffer, and creates a new buffer with the specified target. In order for the new buffer to be correctly populated with data, the mesh data must reside on the CPU. You can check the [Mesh.isReadable](Mesh-isReadable.md) property to determine whether the mesh data is accessible on the CPU.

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

Additional resources: [Target](GraphicsBuffer.Target.md), [GetVertexBuffer](Mesh.GetVertexBuffer.md), [indexBufferTarget](Mesh-indexBufferTarget.md).
