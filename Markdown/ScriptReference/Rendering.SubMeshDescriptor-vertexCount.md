---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-vertexCount.html"
source_sha256: e711bdb6d42a8d28cad9cc183df667d93ab3c02267cc49c217d71e66d4d65bee
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).vertexCount

## Declaration

```csharp
public int vertexCount;
```

### Description

Number of vertices used by the index buffer of this sub-mesh.

Together with [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md), this defines the range of vertices that are possibly used by this sub-mesh.
You must set the vertex count so that `firstVertex+vertexCount` encompasses the whole range
of vertices referenced by the index buffer. For example, if the index buffer contains vertex indices `5,6,100`,
then the `firstVertex` needs to be `5`, while `vertexCount` needs to be `96` (100-5+1).  
  
These values are important for any CPU-based mesh processing, for example
dynamic batching or CPU skinning.  
  
The [bounds](Rendering.SubMeshDescriptor-bounds.md), [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md) and [vertexCount](Rendering.SubMeshDescriptor-vertexCount.md) values are calculated automatically by [Mesh.SetSubMesh](Mesh.SetSubMesh.md), unless
[MeshUpdateFlags.DontRecalculateBounds](Rendering.MeshUpdateFlags.DontRecalculateBounds.md) flag is passed.  
  
Additional resources: [firstVertex](Rendering.SubMeshDescriptor-firstVertex.md).
