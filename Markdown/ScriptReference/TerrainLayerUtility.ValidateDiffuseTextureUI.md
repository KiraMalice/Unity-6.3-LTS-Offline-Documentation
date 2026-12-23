---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerUtility.ValidateDiffuseTextureUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerUtility.ValidateDiffuseTextureUI.html"
source_sha256: c87e4f5c64a1abd5cb1deb485b76d60ccd48cf3873b002ff210f76c9db6e9ec1
---

# [TerrainLayerUtility](TerrainLayerUtility.md).ValidateDiffuseTextureUI

## Declaration

```csharp
public static void ValidateDiffuseTextureUI(Texture2D texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The texture to validate. |

### Description

Checks whether the texture is a valid TerrainLayer diffuse texture. If it detects that the texture is not valid, it displays a warning message that identifies the issue.

A valid diffuse texture must have [TextureWrapMode.Repeat](TextureWrapMode.Repeat.md) wrap mode and mipmaps enabled.
