---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshFilter-sharedMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshFilter-sharedMesh.html"
source_sha256: 94625a771904eadae1c35b8965c9c89cb223b736c3569ecf864c5a5754f2ddd4
---

# [MeshFilter](MeshFilter.md).sharedMesh

[Switch to Manual](../Manual/class-MeshFilter.md "Go to MeshFilter Component in the Manual")

## Declaration

```csharp
public Mesh sharedMesh;
```

### Description

Returns the shared mesh of the mesh filter.

It is recommended to use this function only for **reading mesh data**
and not for writing, since you might modify imported assets and all objects
that use this mesh will be affected.
Also, be aware that is not possible to undo the changes done to this mesh.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Permanently scales the size of the mesh by a factor.

    float scaleFactor = 2f;

    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().sharedMesh;

        Vector3[] vertices = mesh.vertices;
        for (int p = 0; p < vertices.Length; p++)
        {
            vertices[p] *= scaleFactor;
        }
        mesh.vertices = vertices;
        mesh.RecalculateNormals();
    }
}
```
