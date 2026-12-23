---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VertexChannelCompressionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VertexChannelCompressionFlags.html"
source_sha256: 047266742091fcf86cacb2a29d823a8886f210abd7a92f480687e74948d14f78
---

# VertexChannelCompressionFlags

enumeration

## Declaration

```csharp

```

### Description

Use these enum flags to specify which elements of a vertex to compress.

Default settings: Position and TexCoord1 are uncompressed because high precision is usually desired. Everything else is compressed to save memory and conserve bandwidth.

### Properties

| Property | Description |
| --- | --- |
| [None](VertexChannelCompressionFlags.None.md) | Vertex compression disabled. |
| [Position](VertexChannelCompressionFlags.Position.md) | Position compression enabled. |
| [Normal](VertexChannelCompressionFlags.Normal.md) | Normal compression enabled. |
| [Tangent](VertexChannelCompressionFlags.Tangent.md) | Tangent compression enabled. |
| [Color](VertexChannelCompressionFlags.Color.md) | Color compression enabled. |
| [TexCoord0](VertexChannelCompressionFlags.TexCoord0.md) | Texture coordinate 0 compression enabled. |
| [TexCoord1](VertexChannelCompressionFlags.TexCoord1.md) | Texture coordinate 1 compression enabled. |
| [TexCoord2](VertexChannelCompressionFlags.TexCoord2.md) | Texture coordinate 2 compression enabled. |
| [TexCoord3](VertexChannelCompressionFlags.TexCoord3.md) | Texture coordinate 3 compression enabled. |
