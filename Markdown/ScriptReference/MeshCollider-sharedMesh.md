---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshCollider-sharedMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshCollider-sharedMesh.html"
source_sha256: 9015a85049de5751134700e540735c4a11c97eba38d0de26ca449ef61ac476ad
---

# [MeshCollider](MeshCollider.md).sharedMesh

[Switch to Manual](../Manual/class-MeshCollider.md "Go to MeshCollider Component in the Manual")

## Declaration

```csharp
public Mesh sharedMesh;
```

### Description

The mesh object used for collision detection.

If prior to setting [sharedMesh](MeshCollider-sharedMesh.md) any of the vertices, indices or triangles of the mesh have been changed then the shapes of the MeshCollider will be rebuilt.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Assigns an arbitrary mesh collider to the current transform

    [SerializeField] Mesh meshToCollide;

    void Start()
    {
        if (!meshToCollide)
        {
            Debug.LogError("Assign a mesh in the inspector");
            return;
        }
        MeshCollider meshCollider = gameObject.AddComponent<MeshCollider>();
        meshCollider.sharedMesh = meshToCollide;
    }
}
```
