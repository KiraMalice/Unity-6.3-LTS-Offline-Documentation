---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.MeshData-subMeshCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.MeshData-subMeshCount.html"
source_sha256: e50319745889d7fe8989df1c5f64ee148fbcfe8c86a0e9b959bb26f2c68bae36
---

# [Mesh.MeshData](Mesh.MeshData.md).subMeshCount

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public int subMeshCount;
```

### Description

The number of sub-meshes in the `MeshData`.

Each sub-mesh corresponds to a [Material](Material.md) in a [Renderer](Renderer.md), such as [MeshRenderer](MeshRenderer.md) or [SkinnedMeshRenderer](SkinnedMeshRenderer.md). A sub-mesh consists of a list of triangles, which refer to a set of vertices. Vertices can be shared between multiple sub-meshes.  
  
If the `MeshData` is writeable, you can set the number of sub-meshes using this property. If the `MeshData` is read-only, this property is read-only.  
  
Setting the submesh count to 0 clears any generated Mesh LODs.  
  
Additional resources: [Mesh.subMeshCount](Mesh-subMeshCount.md), [GetSubMesh](Mesh.MeshData.GetSubMesh.md), [SetSubMesh](Mesh.MeshData.SetSubMesh.md), [GetIndices](Mesh.MeshData.GetIndices.md), [Mesh.AllocateWritableMeshData](Mesh.AllocateWritableMeshData.md), [Mesh.AcquireReadOnlyMeshData](Mesh.AcquireReadOnlyMeshData.md).
