---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlas.GetSprites.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlas.GetSprites.html"
source_sha256: faa162cd14dd68f5afb0f3b67454412ef546b9639a7ee090afdc0fc38ecdf64f
---

# [SpriteAtlas](U2D.SpriteAtlas.md).GetSprites

## Declaration

```csharp
public int GetSprites(Sprite[] sprites);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprites | Array of [Sprite](Sprite.md) that will be filled. |

### Returns

**int**
The size of the returned array.

### Description

Clone all the [Sprite](Sprite.md) in this atlas and fill them into the supplied array.

The array will not be resized if it doesn't contain enough elements to be filled. Please use [SpriteAtlas.spriteCount](U2D.SpriteAtlas-spriteCount.md) to determine the size for the array.  
  
Due to the nature of the packing algorithm, Sprites in this list are sorted by their area size, in descending order.

---

## Declaration

```csharp
public int GetSprites(Sprite[] sprites,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprites | Array of [Sprite](Sprite.md) that will be filled. |
| name | The name of the [Sprite](Sprite.md). |

### Description

Clone all the [Sprite](Sprite.md) matching the name in this atlas and fill them into the supplied array.
