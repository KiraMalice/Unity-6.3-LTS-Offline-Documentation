---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-uv7.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-uv7.html"
source_sha256: 27b308b502e7d9bdc09a8bffbc1d945a8251e936cf66c95a776451ade3e1ba56
---

# [Mesh](Mesh.md).uv7

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Vector2[] uv7;
```

### Description

The texture coordinates (UVs) in the seventh channel.

This channel is also commonly called "UV6". It maps to the shader semantic `TEXCOORD6`. When you call [Mesh.HasVertexAttribute](Mesh.HasVertexAttribute.md), this channel corresponds to [VertexAttribute.TexCoord6](Rendering.VertexAttribute.TexCoord6.md).  
  
Unity stores UVs in 0-1 space. [0,0] represents the bottom-left corner of the texture, and [1,1] represents the top-right. Values are not clamped; you can use values below 0 and above 1 if needed.  
  
This property is supported for backwards compatibility, but the newer [GetUVs](Mesh.GetUVs.md) and [SetUVs](Mesh.SetUVs.md) functions allow you to access the same data in a more user-friendly way, and use a Vector3 or Vector4 value if you need to.  
  
This property returns a copy of the data. This means that it causes a heap memory allocation. It also means that to make changes to the original data, you must update the copy and then reassign the updated copy to the mesh.  
  
The following example demonstrates how to create an array to hold UV data, assign texture coordinates to it, and then assign it to the mesh.

```csharp
// Generate planar uv coordinates for the seventh uv set

using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        Vector3[] vertices = mesh.vertices;
        Vector2[] uvs = new Vector2[vertices.Length];

        for (int i = 0; i < uvs.Length; i++)
        {
            uvs[i] = new Vector2(vertices[i].x, vertices[i].z);
        }
        mesh.uv7 = uvs;
    }
}
```

Additional resources: [GetUVs](Mesh.GetUVs.md), [SetUVs](Mesh.SetUVs.md), [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
