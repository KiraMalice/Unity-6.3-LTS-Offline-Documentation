---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BlendShapeBufferRange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BlendShapeBufferRange.html"
source_sha256: 9a93000879921d25cf7818527416aaa71ae71ca7ea9faa5a95818c8a67c71d7f
---

# BlendShapeBufferRange

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes the location of blend shape vertex data in a [GraphicsBuffer](GraphicsBuffer.md).

When you call [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md) with [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md), Unity returns a [GraphicsBuffer](GraphicsBuffer.md) that contains blend shape vertex data, ordered by blend shape.  
  
When you call [Mesh.GetBlendShapeBufferRange](Mesh.GetBlendShapeBufferRange.md) for a given blend shape, Unity returns this struct. Use this struct to locate the data for that blend shape in the `GraphicsBuffer`.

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
        for (int blendShapeIndex = 0; blendShapeIndex  < mesh.blendShapeCount; ++blendShapeIndex)
        {
            // Fetch which indices in the buffer that is part of this Blend Shape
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

Additional resources: [Mesh.GetBlendShapeBuffer](Mesh.GetBlendShapeBuffer.md), [Mesh.GetBlendShapeBufferRange](Mesh.GetBlendShapeBufferRange.md), [BlendShapeBufferLayout.PerShape](Rendering.BlendShapeBufferLayout.PerShape.md).

### Properties

| Property | Description |
| --- | --- |
| [endIndex](BlendShapeBufferRange-endIndex.md) | The index of the last blend shape vertex for the requested blend shape. |
| [startIndex](BlendShapeBufferRange-startIndex.md) | The index of the first blend shape vertex for the requested blend shape. |
