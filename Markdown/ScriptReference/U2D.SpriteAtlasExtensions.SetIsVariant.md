---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.SetIsVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.SetIsVariant.html"
source_sha256: 47b6f5f48c7bf8564e090769688ac9b9f2d2f07b6acb152c870084be00e6c630
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).SetIsVariant

## Declaration

```csharp
public static void SetIsVariant(U2D.SpriteAtlas spriteAtlas,
bool value);
```

### Description

Sets whether this Sprite Atlas is a variant or not.

A Variant will not repack a new texture from the packable list. Instead, it will duplicate the master's packed texture and downscale it according to SpriteAtlasExtensions.SetVariantMultiplier and save this scaled texture.  
  
Additional resources: [SpriteAtlasExtensions.SetMasterAtlas](U2D.SpriteAtlasExtensions.SetMasterAtlas.md).
