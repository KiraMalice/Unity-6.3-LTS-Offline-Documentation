---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.Normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.Normal.html"
source_sha256: 13ea8c1c9aa3310151eb879f17c23c28783c95b528c0abe2fdb1fcd2784ac279
---

# [VertexAttribute](Rendering.VertexAttribute.md).Normal

## Declaration

```csharp

```

### Description

The direction perpendicular to the surface at the vertex position.

This attribute is optional but plays an important role, for example, in lighting calculations.  
  
Normals are commonly represented using the [Vector3](Vector3.md) format, which consists of three 32-bit floating-point values, resulting in 12 bytes per vertex. If [vertex compression](../Manual/configure-vertex-compression.md) is applied to this attribute, each component is compressed to 16-bit floating point values, reducing the total to 6 bytes per vertex.  
  
This attribute corresponds to the `NORMAL` semantic in the HLSL shading language.  
  
You can access vertex normals using methods such as [Mesh.GetNormals](Mesh.GetNormals.md) and [Mesh.SetNormals](Mesh.SetNormals.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
