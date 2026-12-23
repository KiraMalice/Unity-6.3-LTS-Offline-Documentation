---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.RecalculateTangents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.RecalculateTangents.html"
source_sha256: 180a1dc02d4b46d5375a0b6566ce2e3a8836b3e8b557a30da9bb9226bd312b5d
---

# [Mesh](Mesh.md).RecalculateTangents

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void RecalculateTangents(Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Recalculates the tangents of the Mesh from the normals and texture coordinates.

After modifying the vertices and the normals of the Mesh, tangents need to be updated if the Mesh is rendered using Shaders that reference normal maps.
Unity calculates tangents using the vertex positions, normals and texture coordinates of the Mesh.  
  
`RecalculateTangents` adds a tangent attribute to the vertex, or changes the tangent attribute to the correct format. The attribute has a dimension of 4 and uses the [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md) format. `RecalculateTangents` adds the attribute even if the Mesh doesn't have any vertices.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        mesh.RecalculateTangents();
    }
}
```

`RecalculateTangents` converts Mesh vertex position, normal and UV0 data to [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md) format, if the format is different.  
  
If the Mesh does not have normals, texture coordinates or triangles, then the tangents are all set to a (1,0,0,1) vector.  
  
Additional resources: [RecalculateNormals](Mesh.RecalculateNormals.md).
