---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.BlendWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.BlendWeight.html"
source_sha256: 7c1e4803c64218f1c745af09f02df11061394399be2bdf84950268aa14a538d2
---

# [VertexAttribute](Rendering.VertexAttribute.md).BlendWeight

## Declaration

```csharp

```

### Description

The values that describe how much influence bones have on a vertex in skinning calculations.

This attribute is optional. Up to four weights can be included in the vertex stream.  
  
Blend weights are commonly represented using floats.   
  
This attribute corresponds to the `BLENDWEIGHTS` semantic in the HLSL shading language.  
  
You can set blend weights for vertices using methods such as [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
