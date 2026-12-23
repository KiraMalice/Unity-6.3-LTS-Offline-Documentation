---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-ignoreMipmapLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-ignoreMipmapLimit.html"
source_sha256: 14827246ee25d9593cea96055876f6b8826960b000f8d3dee2b4b09599f39acd
---

# [TextureImporterSettings](TextureImporterSettings.md).ignoreMipmapLimit

## Declaration

```csharp
public bool ignoreMipmapLimit;
```

### Description

Enable this flag for textures that should ignore mipmap limit settings.

This has no effect if the [textureShape](TextureImporterSettings-textureShape.md) is not `Texture2D` or `Texture2DArray`. Also, this has no effect on textures without mipmaps. For additional information, see [Texture2D.ignoreMipmapLimit](Texture2D-ignoreMipmapLimit.md) and [Texture2DArray.ignoreMipmapLimit](Texture2DArray-ignoreMipmapLimit.md).
By default, an imported texture asset has mipmap limits enabled, and uses the global mipmap limit. If you imported a Texture2DArray asset in Unity version 2023.1 or earlier, the asset will continue to ignore mipmap limits to ensure consistent behavior when upgrading.  
  
Additional resources: [Texture2D.ignoreMipmapLimit](Texture2D-ignoreMipmapLimit.md), [Texture2DArray.ignoreMipmapLimit](Texture2DArray-ignoreMipmapLimit.md), [mipmapEnabled](TextureImporterSettings-mipmapEnabled.md).
