---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/TextureStreaming-override-mipmap-level.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/TextureStreaming-override-mipmap-level.html"
source_sha256: 45624b621cefe1ac15761d0331b915043d78ed15c13ac994ab37e72d3c6e9c1b
---

# Override the mipmap level of a texture

Override the mipmap level to influence which level Unity loads, rather than relying only on automatic mipmap streaming. You can do this in either of the following ways:

- The **Priority** property in the **Texture Import Settings** window of the texture.
- The [Texture2D.requestedMipmapLevel](../ScriptReference/Texture2D-requestedMipmapLevel.md) API.

## Use the Priority property

Follow these steps:

1. Select the texture asset in the **Project** window.
2. In the **Texture Import Settings** window, in the **Advanced** section, set a **Priority** value between –128 and 127.

When Unity needs to reduce mipmap levels to meet the memory limit, it considers textures in priority order from low to high until it meets the limit. This means textures with a higher priority value are more likely to keep their higher-resolution mipmap levels.

Unity removes a mipmap level of a lower-priority texture every time it considers textures at that priority or higher. For example, if you set one texture to a **Priority** of 1 and another texture to a **Priority** of 5, Unity might remove four mipmap levels before it considers the second texture.

You can also use the following APIs to set the **Priority** value:

- [TextureImporter.streamingMipmapsPriority](../ScriptReference/TextureImporter-streamingMipmapsPriority.md)
- [Texture2D.streamingMipmapsPriority](../ScriptReference/Texture2D-streamingMipmapsPriority.md)
- [IHVImageFormatImporter.streamingMipmapsPriority](../ScriptReference/IHVImageFormatImporter-streamingMipmapsPriority.md)

## Use the API

The [Texture2D.requestedMipmapLevel](../ScriptReference/Texture2D-requestedMipmapLevel.md) API sets a specific mipmap level, overriding the level mipmap streaming would calculate. This is also necessary for [objects Unity can’t calculate a level for](TextureStreaming-use.md#unsupported). Use the following APIs:

- [Texture2D.requestedMipmapLevel](../ScriptReference/Texture2D-requestedMipmapLevel.md) to request that Unity overrides the mipmap level of the texture.
- [Texture2D.IsRequestedMipmapLevelLoaded](../ScriptReference/Texture2D.IsRequestedMipmapLevelLoaded.md) to check if Unity finished loading your requested mipmap level.
- [Texture2D.ClearRequestedMipmapLevel](../ScriptReference/Texture2D.ClearRequestedMipmapLevel.md) if you no longer want to override the mipmap level.

For a basic example that pins a texture to a fixed mipmap level, refer to [Texture2D.requestedMipmapLevel](../ScriptReference/Texture2D-requestedMipmapLevel.md).

To manually calculate a level from the camera position, use the [Mesh.GetUVDistributionMetric](../ScriptReference/Mesh.GetUVDistributionMetric.md) API to estimate the UV density of a mesh. For example code, refer to [Mesh.GetUVDistributionMetric](../ScriptReference/Mesh.GetUVDistributionMetric.md).

The level you request is still subject to your [texture quality settings](class-QualitySettings.md#Textures). The mipmap limit can cap the resolution, so a requested level of 0 might not load the texture’s full resolution. Unity can also reduce the loaded level to stay within the [memory budget](TextureStreaming-configure.md#memory-budget), limited by the **Max Level Reduction** value and in order of texture streaming **Priority**.

### Override mipmap levels on all textures

Use [Texture.streamingTextureForceLoadAll](../ScriptReference/Texture-streamingTextureForceLoadAll.md) to load all mipmap levels for all textures.

## Additional resources

- [TextureImporter.streamingMipmaps](../ScriptReference/TextureImporter-streamingMipmaps.md)
- [IHVImageFormatImporter.streamingMipmaps](../ScriptReference/IHVImageFormatImporter-streamingMipmaps.md)
