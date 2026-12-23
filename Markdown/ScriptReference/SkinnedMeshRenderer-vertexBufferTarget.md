---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer-vertexBufferTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer-vertexBufferTarget.html"
source_sha256: 043c96911432facd246b46ea16c1d79b6fee9938fa835aa2d07a7bd1b9930446
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).vertexBufferTarget

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer.Target vertexBufferTarget;
```

### Description

The intended target usage of the skinned mesh GPU vertex buffer.

By default, skinned mesh renderer vertex buffers have [GraphicsBuffer.Target.Vertex](GraphicsBuffer.Target.Vertex.md) usage target. If you want to access
the vertex buffer from a compute shader, additional targets need to be requested, for example
[GraphicsBuffer.Target.Raw](GraphicsBuffer.Target.Raw.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // Mark the vertex buffer as needing "Raw"
        // (ByteAddressBuffer, RWByteAddressBuffer in HLSL shaders)
        // access. We can then use GetVertexBuffer and
        // use it with compute shaders.
        GetComponent<SkinnedMeshRenderer>().vertexBufferTarget |= GraphicsBuffer.Target.Raw;
    }
}
```

Additional resources: [Target](GraphicsBuffer.Target.md), [GetVertexBuffer](SkinnedMeshRenderer.GetVertexBuffer.md), [GetPreviousVertexBuffer](SkinnedMeshRenderer.GetPreviousVertexBuffer.md).
