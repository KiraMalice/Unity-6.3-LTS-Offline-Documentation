---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterPlatformSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterPlatformSettings.html"
source_sha256: 91bb078a1af519d5c89385dda36c842b14f7e09e42fccea1f38650ab8e6bc1ff
---

# TextureImporterPlatformSettings

class in
UnityEditor

## Declaration

```csharp

```

### Description

Stores platform specifics settings of a [TextureImporter](TextureImporter.md).

Additional resources: TextureImporter.

### Properties

| Property | Description |
| --- | --- |
| [allowsAlphaSplitting](TextureImporterPlatformSettings-allowsAlphaSplitting.md) | Allows Alpha splitting on the imported texture when needed (for example ETC1 compression for textures with transparency). |
| [androidETC2FallbackOverride](TextureImporterPlatformSettings-androidETC2FallbackOverride.md) | Override for ETC2 decompression fallback on Android devices that don't support ETC2. |
| [compressionQuality](TextureImporterPlatformSettings-compressionQuality.md) | The quality of Crunch texture compression. The range is 0 through 100. A higher quality means larger textures and longer compression times. |
| [crunchedCompression](TextureImporterPlatformSettings-crunchedCompression.md) | Use crunch compression when available. |
| [format](TextureImporterPlatformSettings-format.md) | Format of imported texture. |
| [ignorePlatformSupport](TextureImporterPlatformSettings-ignorePlatformSupport.md) | Ignores platform support checks for the selected texture format. |
| [maxTextureSize](TextureImporterPlatformSettings-maxTextureSize.md) | Maximum texture size. |
| [name](TextureImporterPlatformSettings-name.md) | Name of the build target. |
| [overridden](TextureImporterPlatformSettings-overridden.md) | Set to true in order to override the Default platform parameters by those provided in the TextureImporterPlatformSettings structure. |
| [resizeAlgorithm](TextureImporterPlatformSettings-resizeAlgorithm.md) | For Texture to be scaled down choose resize algorithm. ( Applyed only when Texture dimension is bigger than Max Size ). |
| [textureCompression](TextureImporterPlatformSettings-textureCompression.md) | Compression of imported texture. |

### Public Methods

| Method | Description |
| --- | --- |
| [CopyTo](TextureImporterPlatformSettings.CopyTo.md) | Copy parameters into another TextureImporterPlatformSettings object. |
