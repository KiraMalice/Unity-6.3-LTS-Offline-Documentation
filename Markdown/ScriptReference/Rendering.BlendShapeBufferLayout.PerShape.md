---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BlendShapeBufferLayout.PerShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BlendShapeBufferLayout.PerShape.html"
source_sha256: 351248fb75f77d9608f973dd61eaeab6138df3ada531d72c4f395dc78a7b26ff
---

# [BlendShapeBufferLayout](Rendering.BlendShapeBufferLayout.md).PerShape

## Declaration

```csharp

```

### Description

Use this enum to get the blend shape data in blend shape order.

When you call [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md) with this option, it returns a [GraphicsBuffer](GraphicsBuffer.md) containing blend shape vertex data ordered by blend shape.  
  
In this buffer, each blend shape vertex comprises:

- An int that represents the index of the mesh vertex to which this data relates.
- A [Vector3](Vector3.md) that represents the position delta.
- A [Vector3](Vector3.md) that represents the normal delta.
- A [Vector3](Vector3.md) that represents the tangent delta.

In this buffer, all the data for each blend shape vertex is contiguous. The data layout is as follows:  
  
\* All blend shape vertices that belong to a single blend shape are stored contiguously, followed by all blend shape vertices that belong to another blend shape, and so on  
  
The contiguous blend shape vertex data is stored as an array of 32-bit values. You must manually convert the data to an appropriate type.  
  
To determine which data relates to which blend shape, use [Mesh.GetBlendShapeBufferRange](Mesh.GetBlendShapeBufferRange.md).  
  
Unity creates this buffer when it creates the mesh. Accessing this buffer does not result in additional memory allocations.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public Mesh mesh;
    public ComputeShader computeShader;

    void Start()
    {
        // Fetch GraphicsBuffer with Blend Shape data, ordered per shape, from the mesh
        var perShapeBuffer = mesh.GetBlendShapeBuffer(BlendShapeBufferLayout.PerShape);

        // Set Blend Shape data buffer to a compute shader
        computeShader.SetBuffer(0, "PerShape_BlendShapeBuffer", perShapeBuffer);

        // Dispatch compute shader and access Blend Shape Data on the GPU
        computeShader.Dispatch(0, 64, 1, 1);

        // Dispose of GraphicsBuffer to avoid leaking memory
        perShapeBuffer.Dispose();
    }
}
```

Additional resources: [Mesh data: blend shapes](../Manual/AnatomyofaMesh.md#blend-shapes.html), [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md), UnityEngine.BlendShapeBufferRange.
