---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.BlendIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.BlendIndices.html"
source_sha256: 0e9d6cb737496f8a6549cc546bcec26377309526beca0d160fb450869de14309
---

# [VertexAttribute](Rendering.VertexAttribute.md).BlendIndices

## Declaration

```csharp

```

### Description

The indices that map a vertex to specific bones in skinning calculations.

This attribute is optional. Up to four indices can be included in the vertex stream.  
  
Blend weights are commonly represented using integers.  
  
This attribute corresponds to the `BLENDINDICES` semantic in the HLSL shading language.  
  
You can set blend indices for vertices using methods such as [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
