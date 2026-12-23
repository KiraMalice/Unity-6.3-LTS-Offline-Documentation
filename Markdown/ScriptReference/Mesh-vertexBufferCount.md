---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-vertexBufferCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-vertexBufferCount.html"
source_sha256: b94b44af0705447e5f0b38b78d0d7d130b0d6c27e4ac3ba0f09a322de9ab69ce
---

# [Mesh](Mesh.md).vertexBufferCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int vertexBufferCount;
```

### Description

Gets the number of vertex buffers present in the Mesh. (Read Only)

Most Meshes contain only one vertex buffer, but some (such as skinned Meshes on some platforms)
might contain more than one. This property is mostly useful together with [GetNativeVertexBufferPtr](Mesh.GetNativeVertexBufferPtr.md)
to enable Mesh manipulation from [native code plugins](../Manual/native-plugin-interface.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        // Create a Mesh with custom vertex data layout:
        // position and normal go into stream 0,
        // color goes into stream 1.
        var mesh = new Mesh();
        mesh.SetVertexBufferParams(10,
            new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3, stream:0),
            new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float32, 3, stream:0),
            new VertexAttributeDescriptor(VertexAttribute.Color, VertexAttributeFormat.UNorm8, 4, stream:1));

        // Prints 2 (two vertex streams)
        Debug.Log($"Vertex stream count: {mesh.vertexBufferCount}");

        // Cleanup
        Object.DestroyImmediate(mesh);
    }
}
```

Additional resources: [Native code plugins](../Manual/native-plugin-interface.md), [GetNativeVertexBufferPtr](Mesh.GetNativeVertexBufferPtr.md), [SetVertexBufferParams](Mesh.SetVertexBufferParams.md), [GetVertexAttributeOffset](Mesh.GetVertexAttributeOffset.md).
