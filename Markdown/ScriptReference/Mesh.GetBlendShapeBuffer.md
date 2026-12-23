---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBlendShapeBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBlendShapeBuffer.html"
source_sha256: 609fa8c010879bc770b002b6adb6f71fe419670bb5017c0291c652c04e5b47ce
---

# [Mesh](Mesh.md).GetBlendShapeBuffer

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public GraphicsBuffer GetBlendShapeBuffer(Rendering.BlendShapeBufferLayout layout);
```

## Declaration

```csharp
public GraphicsBuffer GetBlendShapeBuffer();
```

### Parameters

| Parameter | Description |
| --- | --- |
| layout | Which buffer to access. The default value is [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md). |

### Returns

**GraphicsBuffer**
The blend shape vertex data as a [GraphicsBuffer](GraphicsBuffer.md).

### Description

Retrieves a [GraphicsBuffer](GraphicsBuffer.md) that provides direct read and write access to GPU blend shape vertex data.

The buffer that this function returns is called the blend shape buffer. It contains blend shape vertices, which the GPU uses to deform the mesh into blend shapes.  
  
There are two blend shape buffers that you can access. They use different layout patterns, and contain slightly different data. For more information, see [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md) and [BlendShapeBufferLayout.PerVertex](Rendering.BlendShapeBufferLayout.PerVertex.md). Compute shader support is required to access this buffer.  
  
The version of this function that takes no parameter is equivalent to calling it with [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md) as argument.  
  
[Mesh.isReadable](Mesh-isReadable.md) does not need to be `true` to access this data.  
  
After using this buffer, you should dispose of it.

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

        // Fetch GraphicsBuffer with Blend Shape data, ordered per vertex, from the mesh
        var perVertexBuffer = mesh.GetBlendShapeBuffer(BlendShapeBufferLayout.PerVertex);

        // Set Blend Shape data buffers to a compute shader
        computeShader.SetBuffer(0, "PerShape_BlendShapeBuffer", perShapeBuffer);
        computeShader.SetBuffer(0, "PerVertex_BlendShapeBuffer", perVertexBuffer);

        // Dispatch compute shader and access Blend Shapes on the GPU, both per vertex and per shape
        computeShader.Dispatch(0, 64, 1, 1);

        // Dispose buffers to avoid leaking memory
        perShapeBuffer.Dispose();
        perVertexBuffer.Dispose();
    }
}
```

Additional resources: [Blend shapes](../Manual/AnatomyofaMesh.md#blend-shapes.html), [BlendShapeBufferLayout](Rendering.BlendShapeBufferLayout.md), [Mesh.GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md).
