---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-bounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-bounds.html"
source_sha256: 85378fb7531e8ff554904e7f6a1a8bd6b3998535a537ad5de45123a6ce79fc9d
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).bounds

## Declaration

```csharp
public Bounds bounds;
```

### Description

Bounding box of vertices in local space.

The [bounds](Rendering.SubMeshDescriptor-bounds.md), [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values are calculated automatically by [Mesh.SetSubMesh](Mesh.SetSubMesh.md), unless
[MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed.  
  
Additional resources: [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.GetSubMesh](Mesh.GetSubMesh.md).
