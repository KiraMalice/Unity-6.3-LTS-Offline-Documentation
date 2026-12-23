---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.DoesSourceTextureHaveAlpha.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.DoesSourceTextureHaveAlpha.html"
source_sha256: 6d2a99e26933696f1ed8ec1cf43fce870e9caa41ee5d27ef62a2a9785a784ba9
---

# [TextureImporter](TextureImporter.md).DoesSourceTextureHaveAlpha

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool DoesSourceTextureHaveAlpha();
```

### Description

Allows you to check whether the texture source image has an alpha channel.

This method throws an exception if the texture has not finished importing. For example, it would throw an exception if you called this method in an [AssetPostprocessor.OnPreprocessAsset](AssetPostprocessor.OnPreprocessAsset.md) callback.
