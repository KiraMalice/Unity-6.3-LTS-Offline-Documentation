---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBlendShapeBufferRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBlendShapeBufferRange.html"
source_sha256: 077420a300bc7a10b3c407871540447bb47853eeed6c94086e998b28fbdf2836
---

# [Mesh](Mesh.md).GetBlendShapeBufferRange

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public BlendShapeBufferRange GetBlendShapeBufferRange(int blendShapeIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| blendShapeIndex | Which blend shape to locate the data for. |

### Returns

**BlendShapeBufferRange**
A struct that describes the start and end index of the data for the given blend shape.

### Description

Get the location of blend shape vertex data for a given blend shape.

When you call [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md) with [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md), Unity returns a [GraphicsBuffer](GraphicsBuffer.md) that contains blend shape vertex data, ordered by blend shape.  
  
When you call this function, Unity returns a [BlendShapeBufferRange](BlendShapeBufferRange.md) for the given blend shape. Use it to locate the data for that blend shape in the `GraphicsBuffer`.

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

        // Iterate over all Blend Shapes in a mesh
        for(int blendShapeIndex = 0; blendShapeIndex  < mesh.blendShapeCount; ++blendShapeIndex)
        {
            // Fetch which indices in the buffer that are part of this Blend Shape
            var blendShapeRange = mesh.GetBlendShapeBufferRange(blendShapeIndex);

            // Set the start and end indices of the Blend Shape in the compute shader
            computeShader.SetInt("_StartIndex", (int)blendShapeRange.startIndex);
            computeShader.SetInt("_EndIndex", (int)blendShapeRange.endIndex);

            // Dispatch compute shader and access data between start and end index for this Blend Shape
            computeShader.Dispatch(0, 64, 1, 1);
        }

        // Dispose of GraphicsBuffer to avoid leak memory
        perShapeBuffer.Dispose();
    }
}
```

Additional resources: UnityEngine.BlendShapeBufferRange, [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md), [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md)
