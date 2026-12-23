---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.html"
source_sha256: e3068e4007a0bae54306e02ef8d26351ef13f580fac0018be0d3ffa6d0a448b6
---

# TextureImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp

```

### Description

Texture importer lets you modify [Texture2D](Texture2D.md) import settings from editor scripts.

Settings of this class cover most of the settings exposed in [Texture Import Settings](../Manual/class-TextureImporter.md). Some settings require you to use [TextureImporterSettings](TextureImporterSettings.md). Refer to [TextureImporter.SetTextureSettings](TextureImporter.SetTextureSettings.md)).

### Properties

| Property | Description |
| --- | --- |
| [allowAlphaSplitting](TextureImporter-allowAlphaSplitting.md) | Allows alpha splitting on relevant platforms for this texture. |
| [alphaIsTransparency](TextureImporter-alphaIsTransparency.md) | If the alpha channel of your texture represents transparency, enable this property to dilate the color channels of visible texels into fully transparent areas. This effectively adds padding around transparent areas that prevents filtering artifacts from forming on their edges. Unity does not support this property for HDR textures.This property makes the color data of invisible texels undefined. Disable this property to preserve invisible texels' original color data. |
| [alphaSource](TextureImporter-alphaSource.md) | Select how the alpha of the imported texture is generated. |
| [alphaTestReferenceValue](TextureImporter-alphaTestReferenceValue.md) | Returns or assigns the alpha test reference value. |
| [androidETC2FallbackOverride](TextureImporter-androidETC2FallbackOverride.md) | ETC2 texture decompression fallback override on Android devices that don't support ETC2. |
| [anisoLevel](TextureImporter-anisoLevel.md) | Anisotropic filtering level of the texture. |
| [borderMipmap](TextureImporter-borderMipmap.md) | Keeps texture borders the same when generating mipmaps. |
| [compressionQuality](TextureImporter-compressionQuality.md) | The quality of the texture after Crunch compresses it. The range is 0 through 100. A higher value means a larger, better-quality texture, but a longer compression time because Crunch needs more time to try different texture encodings. |
| [convertToNormalmap](TextureImporter-convertToNormalmap.md) | Convert heightmap to normal map |
| [crunchedCompression](TextureImporter-crunchedCompression.md) | Use crunched compression when available. |
| [fadeout](TextureImporter-fadeout.md) | Fade out mip levels to gray color. |
| [filterMode](TextureImporter-filterMode.md) | Filtering mode of the texture. |
| [flipGreenChannel](TextureImporter-flipGreenChannel.md) | Indicates whether to invert the green channel values of a normal map. |
| [generateCubemap](TextureImporter-generateCubemap.md) | Cubemap generation mode. |
| [heightmapScale](TextureImporter-heightmapScale.md) | Amount of bumpyness in the heightmap. |
| [ignoreMipmapLimit](TextureImporter-ignoreMipmapLimit.md) | Enable this flag for textures that should ignore mipmap limit settings. |
| [ignorePngGamma](TextureImporter-ignorePngGamma.md) | Ignore the Gamma attribute in PNG files. This property does not effect other file formats. |
| [isReadable](TextureImporter-isReadable.md) | Whether Unity stores an additional copy of the imported texture's pixel data in CPU-addressable memory. |
| [maxTextureSize](TextureImporter-maxTextureSize.md) | Maximum texture size. |
| [mipMapBias](TextureImporter-mipMapBias.md) | Mip map bias of the texture. |
| [mipmapEnabled](TextureImporter-mipmapEnabled.md) | Generate Mip Maps. |
| [mipmapFadeDistanceEnd](TextureImporter-mipmapFadeDistanceEnd.md) | Mip level where texture is faded out completely. |
| [mipmapFadeDistanceStart](TextureImporter-mipmapFadeDistanceStart.md) | Mip level where texture begins to fade out. |
| [mipmapFilter](TextureImporter-mipmapFilter.md) | Mipmap filtering mode. |
| [mipmapLimitGroupName](TextureImporter-mipmapLimitGroupName.md) | Name of the texture mipmap limit group to which this texture belongs. |
| [mipMapsPreserveCoverage](TextureImporter-mipMapsPreserveCoverage.md) | Enables or disables coverage-preserving alpha mipmapping. |
| [normalmapFilter](TextureImporter-normalmapFilter.md) | Normal map filtering mode. |
| [npotScale](TextureImporter-npotScale.md) | Scaling mode for non power of two textures. |
| [qualifiesForSpritePacking](TextureImporter-qualifiesForSpritePacking.md) | Returns true if this TextureImporter is setup for Sprite packing. |
| [secondarySpriteTextures](TextureImporter-secondarySpriteTextures.md) | Secondary textures for the imported Sprites. |
| [spriteBorder](TextureImporter-spriteBorder.md) | Border sizes of the generated sprites. |
| [spriteImportMode](TextureImporter-spriteImportMode.md) | Selects Single or Manual import mode for Sprite textures. |
| [spritePivot](TextureImporter-spritePivot.md) | The point in the Sprite object's coordinate space where the graphic is located. |
| [spritePixelsPerUnit](TextureImporter-spritePixelsPerUnit.md) | The number of pixels in the sprite that correspond to one unit in world space. |
| [sRGBTexture](TextureImporter-sRGBTexture.md) | Whether this texture stores data in sRGB (also called gamma) color space. |
| [streamingMipmaps](TextureImporter-streamingMipmaps.md) | Enable mipmap streaming for this texture. |
| [streamingMipmapsPriority](TextureImporter-streamingMipmapsPriority.md) | Relative priority for this texture when reducing memory size in order to hit the memory budget. |
| [swizzleA](TextureImporter-swizzleA.md) | Specifies the source for the texture's alpha color channel data. |
| [swizzleB](TextureImporter-swizzleB.md) | Specifies the source for the texture's blue color channel data. |
| [swizzleG](TextureImporter-swizzleG.md) | Specifies the source for the texture's green color channel data. |
| [swizzleR](TextureImporter-swizzleR.md) | Specifies the source for the texture's red color channel data. |
| [textureCompression](TextureImporter-textureCompression.md) | Compression of imported texture. |
| [textureShape](TextureImporter-textureShape.md) | The shape of the imported texture. |
| [textureType](TextureImporter-textureType.md) | Which type of texture are we dealing with here. |
| [vtOnly](TextureImporter-vtOnly.md) | When enabled, this texture can solely be used in combination with a Texture Stack for Virtual Texturing. When enabled the texture is not guaranteed to be available as a Texture2D in the Player (e.g., not accessible from a script). When disabled, the Player includes the texture both as a Texture2D (e.g., accessible from script) and as a streamable texture in a Texture Stack. |
| [wrapMode](TextureImporter-wrapMode.md) | Texture coordinate wrapping mode. |
| [wrapModeU](TextureImporter-wrapModeU.md) | Texture U coordinate wrapping mode. |
| [wrapModeV](TextureImporter-wrapModeV.md) | Texture V coordinate wrapping mode. |
| [wrapModeW](TextureImporter-wrapModeW.md) | Texture W coordinate wrapping mode for Texture3D. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearPlatformTextureSettings](TextureImporter.ClearPlatformTextureSettings.md) | Clears specific target platform settings. |
| [DoesSourceTextureHaveAlpha](TextureImporter.DoesSourceTextureHaveAlpha.md) | Allows you to check whether the texture source image has an alpha channel. |
| [GetAutomaticFormat](TextureImporter.GetAutomaticFormat.md) | Returns the TextureImporterFormat that would be automatically chosen for this platform. |
| [GetDefaultPlatformTextureSettings](TextureImporter.GetDefaultPlatformTextureSettings.md) | Gets the default platform specific texture settings. |
| [GetPlatformTextureSettings](TextureImporter.GetPlatformTextureSettings.md) | Gets platform specific texture settings. |
| [GetSourceTextureWidthAndHeight](TextureImporter.GetSourceTextureWidthAndHeight.md) | Gets the source texture's width and height. |
| [ReadTextureImportInstructions](TextureImporter.ReadTextureImportInstructions.md) | Reads the active texture output instructions of this TextureImporter. |
| [ReadTextureSettings](TextureImporter.ReadTextureSettings.md) | Read texture settings into TextureImporterSettings class. |
| [SetPlatformTextureSettings](TextureImporter.SetPlatformTextureSettings.md) | Sets specific target platform settings. |
| [SetTextureSettings](TextureImporter.SetTextureSettings.md) | Sets texture importers settings from TextureImporterSettings class. |

### Static Methods

| Method | Description |
| --- | --- |
| [IsDefaultPlatformTextureFormatValid](TextureImporter.IsDefaultPlatformTextureFormatValid.md) | Validates TextureImporterFormat based on the type of the current format (TextureImporterType) and the default platform. |
| [IsPlatformTextureFormatValid](TextureImporter.IsPlatformTextureFormatValid.md) | Validates TextureImporterFormat based on a specified import type (TextureImporterType) and a specified build target (BuildTarget.). |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [assetBundleName](AssetImporter-assetBundleName.md) | Get or set the AssetBundle name. |
| [assetBundleVariant](AssetImporter-assetBundleVariant.md) | Get or set the AssetBundle variant. |
| [assetPath](AssetImporter-assetPath.md) | The path name of the asset for this importer. (Read Only) |
| [importSettingsMissing](AssetImporter-importSettingsMissing.md) | The value is true when no meta file is provided with the imported asset. |
| [userData](AssetImporter-userData.md) | Get or set any user data. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddRemap](AssetImporter.AddRemap.md) | Map a sub-asset from an imported asset (such as an FBX file) to an external Asset of the same type. |
| [GetExternalObjectMap](AssetImporter.GetExternalObjectMap.md) | Gets a copy of the external object map used by the AssetImporter. |
| [RemoveRemap](AssetImporter.RemoveRemap.md) | Removes an item from the map of external objects. |
| [SaveAndReimport](AssetImporter.SaveAndReimport.md) | Save asset importer settings if asset importer is dirty. |
| [SetAssetBundleNameAndVariant](AssetImporter.SetAssetBundleNameAndVariant.md) | Set the AssetBundle name and variant. |
| [SupportsRemappedAssetType](AssetImporter.SupportsRemappedAssetType.md) | Checks if the AssetImporter supports remapping the given asset type. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAtPath](AssetImporter.GetAtPath.md) | Retrieves the asset importer for the asset at path. |
| [GetImportLog](AssetImporter.GetImportLog.md) | Retrieves logs generated during the import of the asset at path. |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
