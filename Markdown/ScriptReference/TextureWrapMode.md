---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureWrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureWrapMode.html"
source_sha256: 0e2db8f589a3681e80f9fcd6b15bedb74145d4bf74561844f65d6773dd7a7dfd
---

# TextureWrapMode

enumeration

## Declaration

```csharp

```

### Description

Wrap mode for textures.

Corresponds to the settings in a [texture inspector](../Manual/class-TextureImporter.md).
Wrap mode determines how texture is sampled when texture coordinates are outside of
the typical 0..1 range. For example, [Repeat](TextureWrapMode.Repeat.md) makes the texture tile, whereas
[Clamp](TextureWrapMode.Clamp.md) makes the texture edge pixels be stretched when outside of of 0..1 range.  
  
Additional resources: [Texture.wrapMode](Texture-wrapMode.md), [texture assets](../Manual/class-TextureImporter.md).

### Properties

| Property | Description |
| --- | --- |
| [Repeat](TextureWrapMode.Repeat.md) | Tiles the texture, creating a repeating pattern. |
| [Clamp](TextureWrapMode.Clamp.md) | Clamps the texture to the last pixel at the edge. |
| [Mirror](TextureWrapMode.Mirror.md) | Tiles the texture, creating a repeating pattern by mirroring it at every integer boundary. |
| [MirrorOnce](TextureWrapMode.MirrorOnce.md) | Mirrors the texture once, then clamps to edge pixels. |
