---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlas.GetSprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlas.GetSprite.html"
source_sha256: 7f822eedfb73e8be84d967b89394e05494feeaaa4606c735ae1bb3c1b428e0b4
---

# [SpriteAtlas](U2D.SpriteAtlas.md).GetSprite

## Declaration

```csharp
public Sprite GetSprite(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the [Sprite](Sprite.md). |

### Description

Clone the first [Sprite](Sprite.md) in this atlas that matches the name packed in this atlas and return it.

The clone will use the packed texture of this atlas. Using the action of SpriteAtlasManager.RequestAtlasCallback will not affect this clone.
