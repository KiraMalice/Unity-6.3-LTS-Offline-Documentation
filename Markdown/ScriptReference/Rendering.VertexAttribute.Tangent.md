---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.Tangent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.Tangent.html"
source_sha256: 25b2d3a74a1429516a83843ce8bd6018262ef89f188be08ef72489681d32614c
---

# [VertexAttribute](Rendering.VertexAttribute.md).Tangent

## Declaration

```csharp

```

### Description

The direction tangential to the surface at the vertex position.

This attribute is optional but plays an important role, for example, in advanced lighting and texture mapping effects such as normal mapping.  
  
Tangents are commonly represented using the [Vector4](Vector4.md) format, which consists of four 32-bit floating-point values, resulting in 16 bytes per vertex. If [vertex compression](../Manual/configure-vertex-compression.md) is applied to this attribute, each component is compressed to 16-bit floating-point values, reducing the total to 8 bytes per vertex.  
  
This attribute corresponds to the `TANGENT` semantic in the HLSL shading language.  
  
You can access vertex tangents using methods such as [Mesh.GetTangents](Mesh.GetTangents.md) and [Mesh.SetTangents](Mesh.SetTangents.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
