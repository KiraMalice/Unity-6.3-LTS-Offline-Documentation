---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.SetVertexBufferParams.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.SetVertexBufferParams.html"
source_sha256: 8e657682a9670bcbd46a2b1ae991c3b578acd7f6e9835c9120e916e573568a50
---

# [Mesh](Mesh.md).SetVertexBufferParams

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void SetVertexBufferParams(int vertexCount,
params VertexAttributeDescriptor[] attributes);
```

## Declaration

```csharp
public void SetVertexBufferParams(int vertexCount,
NativeArray<VertexAttributeDescriptor> attributes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexCount | The number of vertices in the Mesh. |
| attributes | Layout of the vertex data -- which attributes are present, their data types and so on. |

### Description

Sets the vertex buffer size and layout.

Note: This method is designed for advanced users aiming for maximum performance because it operates on the underlying mesh data structures that primarily work on raw index buffers, vertex buffers and mesh subset data. Using this method, Unity performs very little data validation, so you must ensure your data is valid.  
  
 In particular, you must ensure that the index buffer does not contain out-of-bounds indices, and that the SubMesh index range and bounds are
updated via [SetSubMesh](Mesh.SetSubMesh.md).  
  
For information about the difference between the simpler and more advanced methods of assigning data to a Mesh from script, see the notes on the [Mesh](Mesh.md) page.  
  
For details on how to specify a mesh attribute layout, see [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    void Start()
    {
        var mesh = new Mesh();
        // specify vertex layout with:
        // - floating point positions,
        // - half-precision (FP16) normals with two components,
        // - low precision (UNorm8) tangents
        var layout = new[]
        {
            new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3),
            new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float16, 2),
            new VertexAttributeDescriptor(VertexAttribute.Tangent, VertexAttributeFormat.UNorm8, 4),
        };
        var vertexCount = 10;
        mesh.SetVertexBufferParams(vertexCount, layout);

        // ...later on SetVertexBufferData would be used to set the actual vertex data
    }
}
```

If the vertex buffer size exceeds the maximum buffer size that the device supports, the method raises an exception. For more information, see [SystemInfo.maxGraphicsBufferSize](SystemInfo-maxGraphicsBufferSize.md).  
  
Additional resources: [SetVertexBufferData](Mesh.SetVertexBufferData.md), [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md).
