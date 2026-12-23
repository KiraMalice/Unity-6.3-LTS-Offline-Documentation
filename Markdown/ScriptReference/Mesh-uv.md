---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-uv.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-uv.html"
source_sha256: 7866a7ca367c254f3122149ee4db940037135429635403d636c0537810b0ab85
---

# [Mesh](Mesh.md).uv

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Vector2[] uv;
```

### Description

The texture coordinates (UVs) in the first channel.

This channel is also commonly called "UV0". It maps to the shader semantic `TEXCOORD0`. When you call [Mesh.HasVertexAttribute](Mesh.HasVertexAttribute.md), this channel corresponds to [VertexAttribute.TexCoord0](Rendering.VertexAttribute.TexCoord0.md).  
  
By default, Unity uses this channel to store UVs for commonly used textures: diffuse maps, specular maps, and so on.  
  
Unity stores UVs in 0-1 space. [0,0] represents the bottom-left corner of the texture, and [1,1] represents the top-right. Values are not clamped; you can use values below 0 and above 1 if needed.  
  
This property is supported for backwards compatibility, but the newer [GetUVs](Mesh.GetUVs.md) and [SetUVs](Mesh.SetUVs.md) functions allow you to access the same data in a more user-friendly way, and use a Vector3 or Vector4 value if you need to.  
  
This property returns a copy of the data. This means that it causes a heap memory allocation. It also means that to make changes to the original data, you must update the copy and then reassign the updated copy to the mesh.  
  
The following example demonstrates how to create an array to hold UV data, assign texture coordinates to it, and then assign it to the mesh.

```csharp
using UnityEngine;
using System.Collections;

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
        mesh.uv = uvs;
    }
}
```

Additional resources: [GetUVs](Mesh.GetUVs.md), [SetUVs](Mesh.SetUVs.md), [AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
