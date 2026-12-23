---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerUtility.ValidateMaskMapTextureUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerUtility.ValidateMaskMapTextureUI.html"
source_sha256: 1d7c61ff0e72e310ccd0c47eb5c5cdff5eabf6d92dbe2219120c984b46549f0c
---

# [TerrainLayerUtility](TerrainLayerUtility.md).ValidateMaskMapTextureUI

## Declaration

```csharp
public static void ValidateMaskMapTextureUI(Texture2D texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The texture to validate. |

### Description

Checks whether the texture is a valid TerrainLayer mask map texture. If it detects that the texture is not valid, it displays a warning message that identifies the issue.

A valid mask map texture must have [TextureWrapMode.Repeat](TextureWrapMode.Repeat.md) wrap mode and mipmaps enabled.
