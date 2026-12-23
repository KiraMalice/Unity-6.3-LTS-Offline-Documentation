---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttribute.html"
source_sha256: 13ddd2d9783cc3fdc5f125f3ac9f36189e316210136db01bc0fabd5c6c62d4da
---

# VertexAttribute

enumeration

## Declaration

```csharp

```

### Description

Options for the attributes a vertex can store in a mesh.

Vertices in a mesh can store a variety of attributes, such as position, normal, tangent, texture coordinates, or colors. Most attributes are optional, and different meshes may have different sets of attributes. Use this enum together with the [Mesh](Mesh.md) API to modify and reason about the attributes in a given mesh.  
  
Additional resources: [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md), [Mesh.HasVertexAttribute](Mesh.HasVertexAttribute.md), [Mesh.GetVertexAttributes](Mesh.GetVertexAttributes.md).

### Properties

| Property | Description |
| --- | --- |
| [Position](Rendering.VertexAttribute.Position.md) | The location of the vertex in space. |
| [Normal](Rendering.VertexAttribute.Normal.md) | The direction perpendicular to the surface at the vertex position. |
| [Tangent](Rendering.VertexAttribute.Tangent.md) | The direction tangential to the surface at the vertex position. |
| [Color](Rendering.VertexAttribute.Color.md) | The color of the vertex, using the Color or Color32 format. |
| [TexCoord0](Rendering.VertexAttribute.TexCoord0.md) | The primary UV coordinates of the vertex. |
| [TexCoord1](Rendering.VertexAttribute.TexCoord1.md) | The second set of UV coordinates of the vertex. |
| [TexCoord2](Rendering.VertexAttribute.TexCoord2.md) | The third set of UV coordinates of the vertex. |
| [TexCoord3](Rendering.VertexAttribute.TexCoord3.md) | The fourth set of UV coordinates of the vertex. |
| [TexCoord4](Rendering.VertexAttribute.TexCoord4.md) | The fifth set of UV coordinates of the vertex. |
| [TexCoord5](Rendering.VertexAttribute.TexCoord5.md) | The sixth set of UV coordinates of the vertex. |
| [TexCoord6](Rendering.VertexAttribute.TexCoord6.md) | The seventh set of UV coordinates of the vertex. |
| [TexCoord7](Rendering.VertexAttribute.TexCoord7.md) | The eighth set of UV coordinates of the vertex. |
| [BlendWeight](Rendering.VertexAttribute.BlendWeight.md) | The values that describe how much influence bones have on a vertex in skinning calculations. |
| [BlendIndices](Rendering.VertexAttribute.BlendIndices.md) | The indices that map a vertex to specific bones in skinning calculations. |
