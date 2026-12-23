---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-uv2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-uv2.html"
source_sha256: 7804cd0ef6c12e5669fc3ea18b2fef569b9a884707ce763b9735378331280322
---

# [Mesh](Mesh.md).uv2

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Vector2[] uv2;
```

### Description

The texture coordinates (UVs) in the second channel.

This channel is also commonly called "UV1". It maps to the shader semantic `TEXCOORD1`. When you call [Mesh.HasVertexAttribute](Mesh.HasVertexAttribute.md), this channel corresponds to [VertexAttribute.TexCoord1](Rendering.VertexAttribute.TexCoord1.md).  
  
Unity can use this channel to store UVs for baked lightmaps, or input UVs that it uses to calculte final UVs for real-time lightmaps. For more information, see [Lightmap UVs](../Manual/LightingGiUvs.md).  
  
Unity stores UVs in 0-1 space. [0,0] represents the bottom-left corner of the texture, and [1,1] represents the top-right. Values are not clamped; you can use values below 0 and above 1 if needed.  
  
This property is supported for backwards compatibility, but the newer [GetUVs](Mesh.GetUVs.md) and [SetUVs](Mesh.SetUVs.md) functions allow you to access the same data in a more user-friendly way, and use a Vector3 or Vector4 value if you need to.  
  
This property returns a copy of the data. This means that it causes a heap memory allocation. It also means that to make changes to the original data, you must update the copy and then reassign the updated copy to the mesh.  
  
The following example demonstrates how to create an array to hold UV data, assign texture coordinates to it, and then assign it to the mesh.

```csharp
// Generate planar uv coordinates for the second uv set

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
        mesh.uv2 = uvs;
    }
}
```

Additional resources: [GetUVs](Mesh.GetUVs.md), [SetUVs](Mesh.SetUVs.md), [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
