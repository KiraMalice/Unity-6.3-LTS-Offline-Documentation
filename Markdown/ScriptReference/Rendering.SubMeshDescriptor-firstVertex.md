---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-firstVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-firstVertex.html"
source_sha256: 56c64ac02aacb5689c597852cc227cc4b94ccb771d310e40ec408f9f1c85e99a
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).firstVertex

## Declaration

```csharp
public int firstVertex;
```

### Description

First vertex in the index buffer for this sub-mesh.

Together with [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md), this defines the range of vertices that are possibly used by this sub-mesh.
These values are important for any CPU-based mesh processing that would be done, for example
dynamic batching or CPU skinning.  
  
The [bounds](Rendering.SubMeshDescriptor-bounds.md), [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values are calculated automatically by [Mesh.SetSubMesh](Mesh.SetSubMesh.md), unless
[MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed.  
  
Additional resources: [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md).
