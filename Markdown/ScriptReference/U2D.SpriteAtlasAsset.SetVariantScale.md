---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasAsset.SetVariantScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasAsset.SetVariantScale.html"
source_sha256: dd03b86882b1e0a8f9343a96c68fbd2b7130b084b332054e482b9cd8ed58c9ea
---

**Method group is Obsolete**

# [SpriteAtlasAsset](U2D.SpriteAtlasAsset.md).SetVariantScale

## Declaration

```csharp
Obsolete 


public void SetVariantScale(float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The multiplier to downscale the Master Atlas's Texture by, the recommended range is from [0.1 ~ 0.99]. |

### Description

Sets the value used to downscale the Master's Texture.

While packing a Variant [SpriteAtlas](U2D.SpriteAtlas.md), the Master Atlas's packed Texture is duplicated and downscaled according to this value. The resulting new Texture becomes this Atlas's packed Texture.
