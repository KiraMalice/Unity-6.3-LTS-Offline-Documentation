---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasImporter-variantScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasImporter-variantScale.html"
source_sha256: bc9fcbdf42e3c6a6d041167518e0b0b5fc02adca22652a26a5dee0f66e552806
---

# [SpriteAtlasImporter](U2D.SpriteAtlasImporter.md).variantScale

## Declaration

```csharp
public float variantScale;
```

### Description

Value used to downscale the master's texture.

While packing a variant [SpriteAtlas](U2D.SpriteAtlas.md), the master Atlas' packed Texture will be duplicated and scaled according to this value. The resulting new Texture will be the packed Texture of this Atlas.
