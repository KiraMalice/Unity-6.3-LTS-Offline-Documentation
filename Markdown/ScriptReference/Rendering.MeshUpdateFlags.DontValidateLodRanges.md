---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MeshUpdateFlags.DontValidateLodRanges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MeshUpdateFlags.DontValidateLodRanges.html"
source_sha256: 6ac3734cd0a4ce6d1a06bd088927f07b4562006f6827e80452884318a6ae6e4e
---

# [MeshUpdateFlags](Rendering.MeshUpdateFlags.md).DontValidateLodRanges

## Declaration

```csharp

```

### Description

Use this value to disable the validation of Mesh LOD ranges when modifying mesh data.

When you use Mesh.MeshData.SetLodData, [Mesh.SetSubMesh](Mesh.SetSubMesh.md), or [Mesh.ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md) to modify mesh data, Unity's default behavior is to validate the LOD ranges you provided. The validation checks for out-of-bounds index ranges, and Unity throws an exception if it finds any.  
  
 You can make Unity skip the validation by using this flag, which might improve performance. If you use this flag, make sure that you pass valid data to the mesh importer.  
  
Additional resources: Mesh.MeshData.SetLodData, [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.ApplyAndDisposeWritableMeshData](Mesh.ApplyAndDisposeWritableMeshData.md).
