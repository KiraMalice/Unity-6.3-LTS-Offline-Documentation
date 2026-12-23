---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasAsset.SetIsVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasAsset.SetIsVariant.html"
source_sha256: 313b53f15c83e409ad25cd3fb48df0c10fc47a90541c7ead9511785e1fd9c1ce
---

# [SpriteAtlasAsset](U2D.SpriteAtlasAsset.md).SetIsVariant

## Declaration

```csharp
public void SetIsVariant(bool value);
```

### Description

Sets whether this Sprite Atlas is a Variant or not.

A Variant does not repack a new Texture from the packable list. Instead, it duplicates the Master Atlas's packed Texture and downscale it by the SpriteAtlasExtensions.SetVariantMultiplier and saves this scaled Texture.
Additional resources: [SpriteAtlasExtensions.SetMasterAtlas](U2D.SpriteAtlasExtensions.SetMasterAtlas.md).
