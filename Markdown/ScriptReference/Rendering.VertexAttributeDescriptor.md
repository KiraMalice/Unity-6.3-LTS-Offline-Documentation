---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VertexAttributeDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VertexAttributeDescriptor.html"
source_sha256: 53d7a28753ff10f68e7b551b167f2264c2a5d36157bd7f6722e952c7ce68dace
---

# VertexAttributeDescriptor

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Information about a single [VertexAttribute](Rendering.VertexAttribute.md) of a Mesh vertex.

[Mesh](Mesh.md) vertex data comprised of different Vertex Attributes. For example, a vertex can include a Position, Normal, TexCoord0, and Color.
Meshes usually use a known format for data layout, for example, a position is most often a 3-component float vector ([Vector3](Vector3.md)),
but you can also specify non-standard data formats and their layout for a Mesh.  
  
You can use `VertexAttributeDescriptor` to specify custom mesh data layout in [Mesh.SetVertexBufferParams](Mesh.SetVertexBufferParams.md).  
  
Vertex data is laid out in separate "streams" (each stream goes into a separate vertex buffer in the underlying graphics API).
Unity supports up to four vertex streams, but you usually use only one stream. Separate streams are most useful when some vertex attributes don't need to be processed, or you need to give the vertex attributes a specific data layout.  
  
Within each stream, attributes of a vertex are laid out one after another, in this order: [VertexAttribute.Position](Rendering.VertexAttribute.Position.md),
[VertexAttribute.Normal](Rendering.VertexAttribute.Normal.md), [VertexAttribute.Tangent](Rendering.VertexAttribute.Tangent.md), [VertexAttribute.Color](Rendering.VertexAttribute.Color.md), [VertexAttribute.TexCoord0](Rendering.VertexAttribute.TexCoord0.md),
..., [VertexAttribute.TexCoord7](Rendering.VertexAttribute.TexCoord7.md), [VertexAttribute.BlendWeight](Rendering.VertexAttribute.BlendWeight.md), [VertexAttribute.BlendIndices](Rendering.VertexAttribute.BlendIndices.md).  
  
If you include `BlendWeight` or `BlendIndices` attributes in your vertex data, the following applies:

- If you use a layout other than Unity's default stream layout, Unity might reorder your vertex attributes or incorrectly render your vertices in a [SkinnedMeshRenderer](SkinnedMeshRenderer.md).
- Unity puts position, normal, and tangent into the same vertex stream, and uses `float32` format regardless of the format you specify.

1. In the first stream, add [VertexAttribute.Position](Rendering.VertexAttribute.Position.md), [VertexAttribute.Normal](Rendering.VertexAttribute.Normal.md) and [VertexAttribute.Tangent](Rendering.VertexAttribute.Tangent.md).
2. In the second stream, add [VertexAttribute.Color](Rendering.VertexAttribute.Color.md), and [VertexAttribute.TexCoord0](Rendering.VertexAttribute.TexCoord0.md) to [VertexAttribute.TexCoord7](Rendering.VertexAttribute.TexCoord7.md).
3. In the third stream, add [VertexAttribute.BlendWeight](Rendering.VertexAttribute.BlendWeight.md) and [VertexAttribute.BlendIndices](Rendering.VertexAttribute.BlendIndices.md).

All the attributes in the second stream are optional. If you don't include any `Color` or `TexCoord` attributes, add `BlendWeight` and `BlendIndices` to the second stream instead.  
  
Not all [format](Rendering.VertexAttributeDescriptor-format.md) and [dimension](Rendering.VertexAttributeDescriptor-dimension.md) combinations are valid. Specifically, the data size of a vertex attribute
must be a multiple of 4 bytes. For example, a [VertexAttributeFormat.Float16](Rendering.VertexAttributeFormat.Float16.md) format with dimension `3` is not
valid. Additional resources: [SystemInfo.SupportsVertexAttributeFormat](SystemInfo.SupportsVertexAttributeFormat.md).

```csharp
var mesh = new Mesh();
// specify vertex layout with:
// - floating point positions,
// - half-precision (FP16) normals with two components,
// - low precision (UNorm8) tangents
var layout = new[]
{
    new VertexAttributeDescriptor(VertexAttribute.Position, VertexAttributeFormat.Float32, 3),
    new VertexAttributeDescriptor(VertexAttribute.Normal, VertexAttributeFormat.Float16, 2),
    new VertexAttributeDescriptor(VertexAttribute.Tangent, VertexAttributeFormat.UNorm8, 4),
};
var vertexCount = 10;
mesh.SetVertexBufferParams(vertexCount, layout);
```

A C# struct (for use with [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md)) matching this vertex layout could look like this:

```csharp
[System.Runtime.InteropServices.StructLayout(System.Runtime.InteropServices.LayoutKind.Sequential)]
struct ExampleVertex
{
    public Vector3 pos;
    public ushort normalX, normalY;
    public Color32 tangent;
}
```

Additional resources: [Mesh.SetVertexBufferParams](Mesh.SetVertexBufferParams.md), [Mesh.SetVertexBufferData](Mesh.SetVertexBufferData.md), [Mesh.GetVertexAttributes](Mesh.GetVertexAttributes.md).

### Properties

| Property | Description |
| --- | --- |
| [attribute](Rendering.VertexAttributeDescriptor-attribute.md) | The vertex attribute. |
| [dimension](Rendering.VertexAttributeDescriptor-dimension.md) | Dimensionality of the vertex attribute. |
| [format](Rendering.VertexAttributeDescriptor-format.md) | Format of the vertex attribute. |
| [stream](Rendering.VertexAttributeDescriptor-stream.md) | Which vertex buffer stream the attribute should be in. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor-ctor.md) | Create a VertexAttributeDescriptor structure. |
