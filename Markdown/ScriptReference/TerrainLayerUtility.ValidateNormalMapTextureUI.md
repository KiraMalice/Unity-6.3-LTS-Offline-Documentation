---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerUtility.ValidateNormalMapTextureUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerUtility.ValidateNormalMapTextureUI.html"
source_sha256: 3abd0fb9f10db2c9d69614b2a3db0255917c45c4495176c15f1e2ce9d604365b
---

# [TerrainLayerUtility](TerrainLayerUtility.md).ValidateNormalMapTextureUI

## Declaration

```csharp
public static void ValidateNormalMapTextureUI(Texture2D texture,
bool normalMapTextureType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The texture to validate. |
| normalMapTextureType | The return value from the [CheckNormalMapTextureType](TerrainLayerUtility.CheckNormalMapTextureType.md) method indicating whether the texture is imported as a normal map. |

### Description

Checks whether the texture is a valid TerrainLayer normal map texture. If it detects that the texture is not valid, it displays a warning message that identifies the issue.

A valid normal map texture must be correctly imported as a normal map, have [TextureWrapMode.Repeat](TextureWrapMode.Repeat.md) wrap mode and mipmaps enabled.
