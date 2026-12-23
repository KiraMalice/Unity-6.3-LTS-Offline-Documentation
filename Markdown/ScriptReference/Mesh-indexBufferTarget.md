---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-indexBufferTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-indexBufferTarget.html"
source_sha256: e581095eff681c32e1cff15e9fab60b5ac491c53fb16bde20a7c2de76b3e930d
---

# [Mesh](Mesh.md).indexBufferTarget

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer.Target indexBufferTarget;
```

### Description

The intended target usage of the Mesh GPU index buffer.

By default, Mesh index buffers have [GraphicsBuffer.Target.Index](GraphicsBuffer.Target.Index.md) usage target. If you want to access
the mesh index buffer from a compute shader, additional targets need to be requested, for example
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

Additional resources: [Target](GraphicsBuffer.Target.md), [GetIndexBuffer](Mesh.GetIndexBuffer.md), [vertexBufferTarget](Mesh-vertexBufferTarget.md).
