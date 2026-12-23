---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.RecalculateNormals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.RecalculateNormals.html"
source_sha256: fa7c1ff00d185925d3b9c84223c9f3b6ab17d03b4bda09dee38540e04a9ad07f
---

# [Mesh](Mesh.md).RecalculateNormals

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void RecalculateNormals(Rendering.MeshUpdateFlags flags = MeshUpdateFlags.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | Flags controlling the function behavior, see [MeshUpdateFlags](Rendering.MeshUpdateFlags.md). |

### Description

Recalculates the normals of the Mesh from the triangles and vertices.

After modifying the vertices it is often useful to update the normals to reflect the change. Normals are calculated from all shared vertices.  
  
Imported Meshes sometimes don't share all vertices. For example, a vertex at a UV seam is split into two vertices, so the RecalculateNormals function creates normals that are not smooth at the UV seam.  
  
Note that RecalculateNormals does not generate tangents automatically, to do that use [RecalculateTangents](Mesh.RecalculateTangents.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        mesh.RecalculateNormals();
    }
}
```

`RecalculateNormals` converts Mesh vertex position data to [VertexAttributeFormat.Float32](Rendering.VertexAttributeFormat.Float32.md) format, if the format is different.  
  
Additional resources: [RecalculateTangents](Mesh.RecalculateTangents.md).
