---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.AtlasSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.AtlasSettings.html"
source_sha256: ef9eb3c0b27c3416dc43899c54985ec1b3afa383bff52f2df26521eb9d051740
---

# AtlasSettings

struct in
UnityEditor.Sprites

## Declaration

```csharp

```

### Description

Describes the final atlas texture.

Note that if not all Sprites can be fit to an area defined by maxWidth and maxHeight, multiple atlas pages will be generated.

### Properties

| Property | Description |
| --- | --- |
| [allowsAlphaSplitting](Sprites.AtlasSettings-allowsAlphaSplitting.md) | Marks this atlas so that it contains textures that have been flagged for Alpha splitting when needed (for example ETC1 compression for textures with transparency). |
| [anisoLevel](Sprites.AtlasSettings-anisoLevel.md) | Anisotropic filtering level of the atlas texture. |
| [colorSpace](Sprites.AtlasSettings-colorSpace.md) | Desired color space of the atlas. |
| [compressionQuality](Sprites.AtlasSettings-compressionQuality.md) | Quality of atlas texture compression in the range [0..100]. |
| [enableRotation](Sprites.AtlasSettings-enableRotation.md) | Allows Sprite Packer to rotate/flip the Sprite to ensure optimal Packing. |
| [filterMode](Sprites.AtlasSettings-filterMode.md) | Filtering mode of the atlas texture. |
| [format](Sprites.AtlasSettings-format.md) | The format of the atlas texture. |
| [generateMipMaps](Sprites.AtlasSettings-generateMipMaps.md) | Detemines if sprite atlas textures generate mipmaps. |
| [maxHeight](Sprites.AtlasSettings-maxHeight.md) | Maximum height of the atlas texture. |
| [maxWidth](Sprites.AtlasSettings-maxWidth.md) | Maximum width of the atlas texture. |
| [paddingPower](Sprites.AtlasSettings-paddingPower.md) | The amount of extra padding between packed sprites. |
