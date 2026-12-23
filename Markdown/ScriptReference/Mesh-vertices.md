---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-vertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-vertices.html"
source_sha256: dc7236cb9bcaab7f402ebc508940307c614917c4aa69bc36ddc5d79d2f88f029
---

# [Mesh](Mesh.md).vertices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Vector3[] vertices;
```

### Description

Returns a copy of the vertex positions or assigns a new vertex positions array.

The number of vertices in the Mesh is changed by assigning a vertex array with a different number of vertices.  
  
If you resize the vertex array then all other vertex attributes (normals, colors, tangents, UVs) are automatically resized too.
[RecalculateBounds](Mesh.RecalculateBounds.md) is automatically invoked if no vertices have been assigned to the Mesh when setting the vertices.  
  
Note that this method returns the vertices in local space, not in world space.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Mesh mesh;
    Vector3[] vertices;
    void Start()
    {
        mesh = GetComponent<MeshFilter>().mesh;
        vertices = mesh.vertices;
    }

    void Update()
    {
        for (var i = 0; i < vertices.Length; i++)
        {
            vertices[i] += Vector3.up * Time.deltaTime;
        }

        // assign the local vertices array into the vertices array of the Mesh.
        mesh.vertices = vertices;
        mesh.RecalculateBounds();
    }
}
```

**Note:** To make changes to the [vertices](Mesh-vertices.md) it is important to
copy the vertices from the [Mesh](Mesh.md). Once the [vertices](Mesh-vertices.md) have been copied and
changed the [vertices](Mesh-vertices.md) can be reassigned back to the [Mesh](Mesh.md).
