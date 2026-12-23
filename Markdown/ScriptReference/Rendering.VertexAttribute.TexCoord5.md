---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.TexCoord5.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.TexCoord5.html"
source_sha256: bf9102bebbecd90700d1c1799bc0bc87894ddd61f6650a4e305dc447955d8e1f
---

# [VertexAttribute](Rendering.VertexAttribute.md).TexCoord5

## Declaration

```csharp

```

### Description

The sixth set of UV coordinates of the vertex.

This attribute is optional. You can use it to describe additional texture coordinates.  
  
UV coordinates are commonly represented using the [Vector2](Vector2.md) format, which consists of two 32-bit floating-point values, resulting in 8 bytes per vertex. If [vertex compression](../Manual/configure-vertex-compression.md) is applied to this attribute, each component is compressed to 16-bit floating-point values, reducing the total to 4 bytes per vertex.  
  
This attribute corresponds to the `TEXCOORD5` semantic in the HLSL shading language.  
  
You can access vertex UVs using methods such as [Mesh.GetUVs](Mesh.GetUVs.md) and [Mesh.SetUVs](Mesh.SetUVs.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
