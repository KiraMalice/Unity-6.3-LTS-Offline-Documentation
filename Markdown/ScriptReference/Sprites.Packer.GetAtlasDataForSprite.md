---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.Packer.GetAtlasDataForSprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.Packer.GetAtlasDataForSprite.html"
source_sha256: 91ced0da61074f6a400e65092a99e6e0f66dab3bf257e98b71391a95b5446472
---

# [Packer](Sprites.Packer.md).GetAtlasDataForSprite

## Declaration

```csharp
public static void GetAtlasDataForSprite(Sprite sprite,
out string atlasName,
out Texture2D atlasTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | Sprite to query. |
| atlasName | Gets set to the name of the atlas containing the specified Sprite. |
| atlasTexture | Gets set to the Texture containing the specified Sprite. |

### Description

Returns atlasing data for the specified Sprite.
