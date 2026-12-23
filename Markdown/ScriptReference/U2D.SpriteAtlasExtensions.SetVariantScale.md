---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.SetVariantScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.SetVariantScale.html"
source_sha256: 9a8bcee543dd34bc83961cf928c32e030d9ef901651936a99ddeb94caa9f419f
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).SetVariantScale

## Declaration

```csharp
public static void SetVariantScale(U2D.SpriteAtlas spriteAtlas,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Recommended value is [0.1 ~ 0.99]. |

### Description

Set the value used to downscale the master's texture.

While packing a variant [SpriteAtlas](U2D.SpriteAtlas.md) the master atlas's packed texture will be duplicated and scaled according to this value. The resulting new texture will be the packed texture of this atlas.
