---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasAsset.SetMasterAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasAsset.SetMasterAtlas.html"
source_sha256: e80f4c4aa2d65b0cb68e0156ac875fc7383f22f5ea9ac3ecbfde105367086e32
---

# [SpriteAtlasAsset](U2D.SpriteAtlasAsset.md).SetMasterAtlas

## Declaration

```csharp
public void SetMasterAtlas(U2D.SpriteAtlas atlas);
```

### Description

Sets an Atlas to be the Master Atlas.

This method sets a valid Master Atlas to this Atlas but does not automatically turn it into a Variant Sprite Atlas. Use [SpriteAtlasExtensions.SetIsVariant](U2D.SpriteAtlasExtensions.SetIsVariant.md) to turn this Atlas into a Variant.
