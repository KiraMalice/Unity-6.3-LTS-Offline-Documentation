---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubMeshDescriptor-baseVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubMeshDescriptor-baseVertex.html"
source_sha256: 5fa7eb3b336e5e27c1b1ae4820bae3eefd0db77483c796202c427ec832c3946c
---

# [SubMeshDescriptor](Rendering.SubMeshDescriptor.md).baseVertex

## Declaration

```csharp
public int baseVertex;
```

### Description

Offset that is added to each value in the index buffer, to compute the final vertex index.

You can use the Base vertex to achieve meshes that are larger than 65535 vertices while using 16 bit index buffers,
as long as each sub-mesh fits within its own 65535 vertex area. For example, if the index buffer values are 10,11,12 and
`baseVertex` is set to 100000, then effectively vertices 100010, 100011 and 100012 will be
used for rendering.  
  
Additional resources: [Mesh.SetSubMesh](Mesh.SetSubMesh.md), [Mesh.GetSubMesh](Mesh.GetSubMesh.md), [Mesh.SetIndexBufferParams](Mesh.SetIndexBufferParams.md), [Mesh.SetIndexBufferData](Mesh.SetIndexBufferData.md).
