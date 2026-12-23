---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.DontRecalculateBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.DontRecalculateBounds.html"
source_sha256: 52acd9a8465ab8c078df23738f8c73c4792e2f18e903544c5db71ec6f1b8b61f
---

# [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).DontRecalculateBounds

## Declaration

```csharp

```

### Description

Indicates that Unity should not recalculate the bounds when you set Mesh data using [Mesh.SetSubMesh](Mesh.SetSubMesh.md).

When you use [Mesh.SetSubMesh](Mesh.SetSubMesh.md) to modify a Mesh's data, Unity's default behaviour is to re-calculate the values of the [SubMeshDescriptor.bounds](Rendering.SubMeshDescriptor-bounds.md), SubMeshDescriptor.startVertex and
[SubMeshDescriptor.vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) fields from the current vertex and index buffer data.  
  
You can make Unity skip these calculations by using the `MeshUpdateFlags.DontRecalculateBounds` flag. This can be beneficial to performance, however if you use this flag you must make sure that you pass correct values of the `bounds`, `startVertex` and `vertexCount` fields.  
  
Additional resources: [Mesh.SetSubMesh](Mesh.SetSubMesh.md).
