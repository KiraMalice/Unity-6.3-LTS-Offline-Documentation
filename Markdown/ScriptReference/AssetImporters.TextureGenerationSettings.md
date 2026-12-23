---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.TextureGenerationSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.TextureGenerationSettings.html"
source_sha256: 84df6d85b98d02fca6d60f3bb073589b88f2d3ec8d800bdce4236d2e94555078
---

# TextureGenerationSettings

struct in
UnityEditor.AssetImporters

## Declaration

```csharp

```

### Description

Represents how a texture should be generated from calling [TextureGenerator.GenerateTexture](AssetImporters.TextureGenerator.GenerateTexture.md).

### Properties

| Property | Description |
| --- | --- |
| [assetPath](AssetImporters.TextureGenerationSettings-assetPath.md) | Path where the Asset will be placed. |
| [enablePostProcessor](AssetImporters.TextureGenerationSettings-enablePostProcessor.md) | When set to true, the AssetPostprocessor hooks will be called during texture generation. The following will hold for any AssetPostprocessors triggered through TextureGenerator.GenerateTexture - When the postprocessor is invoked AssetPostprocessor.assetPath will be set to the assetPath value in this structure. - The value of AssetPostprocessor.context will be set to null. - Only OnPostprocessTexture, OnPostprocessCubemap, ... is called. The OnPreprocessTexture functions are not called. |
| [platformSettings](AssetImporters.TextureGenerationSettings-platformSettings.md) | Platform settings for generating the texture. |
| [qualifyForSpritePacking](AssetImporters.TextureGenerationSettings-qualifyForSpritePacking.md) | Indicates if the Sprite generated can be used for atlas packing. |
| [secondarySpriteTextures](AssetImporters.TextureGenerationSettings-secondarySpriteTextures.md) | Secondary textures for the generated Sprites. |
| [sourceTextureInformation](AssetImporters.TextureGenerationSettings-sourceTextureInformation.md) | Texture format for the image data. |
| [spriteImportData](AssetImporters.TextureGenerationSettings-spriteImportData.md) | Sprite Asset generation data. |
| [spritePackingTag](AssetImporters.TextureGenerationSettings-spritePackingTag.md) | Tag used for Sprite packing. |
| [textureImporterSettings](AssetImporters.TextureGenerationSettings-textureImporterSettings.md) | Settings for generating texture. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TextureGenerationSettings](AssetImporters.TextureGenerationSettings-ctor.md) | The Constructor initializes to most common value based on the TetureImporterType you pass in. |
