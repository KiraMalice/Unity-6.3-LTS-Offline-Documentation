---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-ignoreMipmapLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-ignoreMipmapLimit.html"
source_sha256: b346c2c82432e6e8d86f7d04fd294787e77325823319a63f44b24b855b0a998b
---

# [TextureImporter](TextureImporter.md).ignoreMipmapLimit

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool ignoreMipmapLimit;
```

### Description

Enable this flag for textures that should ignore mipmap limit settings.

This has no effect if the [textureShape](TextureImporter-textureShape.md) is not `Texture2D` or `Texture2DArray`. Also, this has no effect on textures without mipmaps. For additional information, see [Texture2D.ignoreMipmapLimit](Texture2D-ignoreMipmapLimit.md) and [Texture2DArray.ignoreMipmapLimit](Texture2DArray-ignoreMipmapLimit.md).
By default, an imported texture asset has mipmap limits enabled, and uses the global mipmap limit. If you imported a Texture2DArray asset in Unity version 2023.1 or earlier, the asset will continue to ignore mipmap limits to ensure consistent behavior when upgrading.  
  
Note that imported textures have mipmap limits enabled by default. This code example demonstrates how to use an AssetPostprocessor to explicitly ignore the mipmap limit.

```csharp
#if UNITY_EDITOR
using UnityEditor;

public class ExampleImporter : AssetPostprocessor
{
    void OnPreprocessTexture()
    {
        if (assetPath.Contains("_IgnoreMipmapLimit"))
        {
            TextureImporter textureImporter = (TextureImporter)assetImporter;
            textureImporter.ignoreMipmapLimit = true;
        }
    }
}
#endif
```

Additional resources: [Texture2D.ignoreMipmapLimit](Texture2D-ignoreMipmapLimit.md), [Texture2DArray.ignoreMipmapLimit](Texture2DArray-ignoreMipmapLimit.md), [mipmapEnabled](TextureImporter-mipmapEnabled.md).
