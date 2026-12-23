---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings.html"
source_sha256: d7b0a23a353e74f7cd12357236c3c3f58b159da116c445920ab183ff1a7edb98
---

# TextureImporterSettings

class in
UnityEditor

## Declaration

```csharp

```

### Description

Stores settings of a [TextureImporter](TextureImporter.md).

Additional resources: [TextureImporter](TextureImporter.md).

### Properties

| Property | Description |
| --- | --- |
| [alphaIsTransparency](TextureImporterSettings-alphaIsTransparency.md) | If the alpha channel of your texture represents transparency, enable this property to dilate the color channels of visible texels into fully transparent areas. This effectively adds padding around transparent areas that prevents filtering artifacts from forming on their edges. Unity does not support this property for HDR textures.This property makes the color data of invisible texels undefined. Disable this property to preserve invisible texels' original color data. |
| [alphaSource](TextureImporterSettings-alphaSource.md) | Select how the alpha of the imported texture is generated. |
| [alphaTestReferenceValue](TextureImporterSettings-alphaTestReferenceValue.md) | Returns or assigns the alpha test reference value. |
| [aniso](TextureImporterSettings-aniso.md) | Anisotropic filtering level of the texture. |
| [borderMipmap](TextureImporterSettings-borderMipmap.md) | Enable this to avoid colors seeping out to the edge of the lower Mip levels. Used for light cookies. |
| [convertToNormalMap](TextureImporterSettings-convertToNormalMap.md) | Convert heightmap to normal map? |
| [cubemapConvolution](TextureImporterSettings-cubemapConvolution.md) | Convolution mode. |
| [fadeOut](TextureImporterSettings-fadeOut.md) | Fade out mip levels to gray color? |
| [filterMode](TextureImporterSettings-filterMode.md) | Filtering mode of the texture. |
| [flipbookColumns](TextureImporterSettings-flipbookColumns.md) | The number of columns in the source image for a Texture2DArray or Texture3D. |
| [flipbookRows](TextureImporterSettings-flipbookRows.md) | The number of rows in the source image for a Texture2DArray or Texture3D. |
| [flipGreenChannel](TextureImporterSettings-flipGreenChannel.md) | Indicates whether to invert the green channel values of a normal map. |
| [generateCubemap](TextureImporterSettings-generateCubemap.md) | Cubemap generation mode. |
| [heightmapScale](TextureImporterSettings-heightmapScale.md) | Amount of bumpyness in the heightmap. |
| [ignoreMipmapLimit](TextureImporterSettings-ignoreMipmapLimit.md) | Enable this flag for textures that should ignore mipmap limit settings. |
| [ignorePngGamma](TextureImporterSettings-ignorePngGamma.md) | Ignore the Gamma attribute in PNG files. This property does not effect other file formats. |
| [mipmapBias](TextureImporterSettings-mipmapBias.md) | Mipmap bias of the texture. |
| [mipmapEnabled](TextureImporterSettings-mipmapEnabled.md) | Generate mipmaps for the texture? |
| [mipmapFadeDistanceEnd](TextureImporterSettings-mipmapFadeDistanceEnd.md) | Mip level where texture is faded out to gray completely. |
| [mipmapFadeDistanceStart](TextureImporterSettings-mipmapFadeDistanceStart.md) | Mip level where texture begins to fade out to gray. |
| [mipmapFilter](TextureImporterSettings-mipmapFilter.md) | Mipmap filtering mode. |
| [mipMapsPreserveCoverage](TextureImporterSettings-mipMapsPreserveCoverage.md) | Enables or disables coverage-preserving alpha mipmapping. |
| [normalMapFilter](TextureImporterSettings-normalMapFilter.md) | Normal map filtering mode. |
| [npotScale](TextureImporterSettings-npotScale.md) | Scaling mode for non power of two textures. |
| [readable](TextureImporterSettings-readable.md) | Is texture data readable from scripts. |
| [singleChannelComponent](TextureImporterSettings-singleChannelComponent.md) | Color or Alpha component Single Channel Textures uses. |
| [spriteAlignment](TextureImporterSettings-spriteAlignment.md) | Edge-relative alignment of the sprite graphic. |
| [spriteBorder](TextureImporterSettings-spriteBorder.md) | Border sizes of the generated sprites. |
| [spriteExtrude](TextureImporterSettings-spriteExtrude.md) | The number of blank pixels to leave between the edge of the graphic and the mesh. |
| [spriteGenerateFallbackPhysicsShape](TextureImporterSettings-spriteGenerateFallbackPhysicsShape.md) | Generates a default physics shape for a Sprite if a physics shape has not been set by the user. |
| [spriteMeshType](TextureImporterSettings-spriteMeshType.md) | SpriteMeshType defines the type of Mesh that TextureImporter generates for a Sprite. |
| [spriteMode](TextureImporterSettings-spriteMode.md) | Sprite texture import mode. |
| [spritePivot](TextureImporterSettings-spritePivot.md) | Pivot point of the Sprite relative to its graphic's rectangle. |
| [spritePixelsPerUnit](TextureImporterSettings-spritePixelsPerUnit.md) | The number of pixels in the sprite that correspond to one unit in world space. |
| [spriteTessellationDetail](TextureImporterSettings-spriteTessellationDetail.md) | The tessellation detail to be used for generating the mesh for the associated sprite if the SpriteMode is set to Single. For Multiple sprites, use the SpriteEditor to specify the value per sprite. Valid values are in the range [0-1], with higher values generating a tighter mesh. A default of -1 will allow Unity to determine the value automatically. |
| [sRGBTexture](TextureImporterSettings-sRGBTexture.md) | Whether this texture stores data in sRGB (also called gamma) color space. |
| [streamingMipmaps](TextureImporterSettings-streamingMipmaps.md) | Enable mipmap streaming for this texture. |
| [streamingMipmapsPriority](TextureImporterSettings-streamingMipmapsPriority.md) | Relative priority for this texture when reducing memory size in order to hit the memory budget. |
| [swizzleA](TextureImporterSettings-swizzleA.md) | Specifies the source for the texture's alpha color channel data. |
| [swizzleB](TextureImporterSettings-swizzleB.md) | Specifies the source for the texture's blue color channel data. |
| [swizzleG](TextureImporterSettings-swizzleG.md) | Specifies the source for the texture's green color channel data. |
| [swizzleR](TextureImporterSettings-swizzleR.md) | Specifies the source for the texture's red color channel data. |
| [textureShape](TextureImporterSettings-textureShape.md) | The shape of the imported texture. |
| [textureType](TextureImporterSettings-textureType.md) | Which type of texture are we dealing with here. |
| [vtOnly](TextureImporterSettings-vtOnly.md) | Enable if the texture is purposed solely for use with a Texture Stack for Virtual Texturing. |
| [wrapMode](TextureImporterSettings-wrapMode.md) | Texture coordinate wrapping mode. |
| [wrapModeU](TextureImporterSettings-wrapModeU.md) | Texture U coordinate wrapping mode. |
| [wrapModeV](TextureImporterSettings-wrapModeV.md) | Texture V coordinate wrapping mode. |
| [wrapModeW](TextureImporterSettings-wrapModeW.md) | Texture W coordinate wrapping mode for Texture3D. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyTextureType](TextureImporterSettings.ApplyTextureType.md) | Configure parameters to import a texture for a purpose of type, as described here. |
| [CopyTo](TextureImporterSettings.CopyTo.md) | Copy parameters into another TextureImporterSettings object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Equal](TextureImporterSettings.Equal.md) | Test texture importer settings for equality. |
