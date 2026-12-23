---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-subMeshCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-subMeshCount.html"
source_sha256: 79a7f4e330a0ee758e7a0fa6fb944d28c931ae8fea8aa1b4780603d354e5a9d7
---

# [Mesh](Mesh.md).subMeshCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int subMeshCount;
```

### Description

The number of sub-meshes inside the Mesh object.

Each sub-mesh corresponds to a [Material](Material.md) in a [Renderer](Renderer.md), such as [MeshRenderer](MeshRenderer.md) or [SkinnedMeshRenderer](SkinnedMeshRenderer.md). A sub-mesh consists of a list of triangles, which refer to a set of vertices. Vertices can be shared between multiple sub-meshes.  
  
Additional resources: [GetTriangles](Mesh.GetTriangles.md), [SetTriangles](Mesh.SetTriangles.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        Debug.Log("Submeshes: " + mesh.subMeshCount);
    }
}
```

For advanced lower-level sub-mesh and mesh data manipulation functions, see [SubMeshDescriptor](Rendering.SubMeshDescriptor.md), [SetSubMesh](Mesh.SetSubMesh.md), [SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [SetIndexBufferData](Mesh.SetIndexBufferData.md).  
  
Note that changing `subMeshCount` to a smaller value than it was previously resizes the Mesh index buffer to be smaller. The new index buffer size is set to [SubMeshDescriptor.indexStart](Rendering.SubMeshDescriptor-indexStart.md) of the first removed sub-mesh.
