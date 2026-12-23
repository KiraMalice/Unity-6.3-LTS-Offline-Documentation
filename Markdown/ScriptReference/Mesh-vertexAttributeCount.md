---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-vertexAttributeCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-vertexAttributeCount.html"
source_sha256: 9c2c995505620ae70b9e6208959612b5c9beff0bf8b663c4e526b899b681bd11
---

# [Mesh](Mesh.md).vertexAttributeCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int vertexAttributeCount;
```

### Description

Returns the number of vertex attributes that the mesh has. (Read Only)

This property returns the number of active vertex attributes (see [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md)). Together with
[GetVertexAttribute](Mesh.GetVertexAttribute.md) it can be used to query information about vertex attributes that are present in the mesh,
without needing any managed allocations.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // Create a Mesh with custom vertex data layout
        var mesh = new Mesh();
        mesh.SetVertexBufferParams(10,
            new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3),
            new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float32, 3),
            new VertexAttributeDescriptor(VertexAttribute.Color, VertexAttributeFormat.UNorm8, 4));

        // Prints 3 (three attributes)
        Debug.Log($"Vertex stream count: {mesh.vertexAttributeCount}");

        // Cleanup
        Object.DestroyImmediate(mesh);
    }
}
```

Additional resources: [GetVertexAttribute](Mesh.GetVertexAttribute.md), [GetVertexAttributes](Mesh.GetVertexAttributes.md), [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md).
