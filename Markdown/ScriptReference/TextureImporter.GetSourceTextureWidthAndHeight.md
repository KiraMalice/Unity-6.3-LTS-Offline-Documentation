---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter.GetSourceTextureWidthAndHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter.GetSourceTextureWidthAndHeight.html"
source_sha256: 6a52af27ca664ad3c0e28ee0777c19723f2491f0206918aa9f1dcb71c35653ea
---

# [TextureImporter](TextureImporter.md).GetSourceTextureWidthAndHeight

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public void GetSourceTextureWidthAndHeight(out int width,
out int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The source texture's width. |
| height | The source texture's height. |

### Description

Gets the source texture's width and height.

Texture importer settings can affect the width and height of the imported texture. This method provides the source image's dimensions.
This method throws an exception if the texture has not finished importing. For example, it would throw an exception if you called this method in an [AssetPostprocessor.OnPreprocessAsset](AssetPostprocessor.OnPreprocessAsset.md) callback.
