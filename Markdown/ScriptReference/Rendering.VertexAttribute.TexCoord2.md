---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.TexCoord2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.TexCoord2.html"
source_sha256: 6a2f8487f7dfae84128ff948e7a77720f306609d56ae31bcec55ff4206eb4df3
---

# [VertexAttribute](Rendering.VertexAttribute.md).TexCoord2

## Declaration

```csharp

```

### Description

The third set of UV coordinates of the vertex.

This attribute is optional. The attribute is used for texture mapping, as it defines the UV coordinates used to apply textures to a mesh's surface. Unity can use the tertiary UVs to store input data for real-time lightmap UVs.  
  
UV coordinates are commonly represented using the [Vector2](Vector2.md) format, which consists of two 32-bit floating-point values, resulting in 8 bytes per vertex. If [vertex compression](../Manual/configure-vertex-compression.md) is applied to this attribute, each component is compressed to 16-bit floating-point values, reducing the total to 4 bytes per vertex.  
  
This attribute corresponds to the `TEXCOORD2` semantic in the HLSL shading language.  
  
You can access vertex UVs using methods such as [Mesh.GetUVs](Mesh.GetUVs.md) and [Mesh.SetUVs](Mesh.SetUVs.md).  
  
For more information, refer to [mesh vertex data](../Manual/mesh-vertex-data.md).
