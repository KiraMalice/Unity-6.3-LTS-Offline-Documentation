---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.SpriteUtility.GetSpriteTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.SpriteUtility.GetSpriteTexture.html"
source_sha256: 21ab37fca02a842f74b81604ada3c74bba982918c2038434ce54f7c5f49279e7
---

# [SpriteUtility](Sprites.SpriteUtility.md).GetSpriteTexture

## Declaration

```csharp
public static Texture2D GetSpriteTexture(Sprite sprite,
bool getAtlasData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| getAtlasData | If [Sprite](Sprite.md) is packed, it is possible to access data as if it was on the atlas texture. |

### Description

Returns the generated [Sprite](Sprite.md) texture. If [Sprite](Sprite.md) is packed, it is possible to query for both source and atlas textures.

Note that the sprite atlas cache must be up to date for this API to return valid data.
