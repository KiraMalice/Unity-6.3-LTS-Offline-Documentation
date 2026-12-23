---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetUsedSpritesNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetUsedSpritesNonAlloc.html"
source_sha256: 069bbbe5a1bdab3da960b735afbc0908d48d5f0e238a8d21008a47d803d425bf
---

# [Tilemap](Tilemaps.Tilemap.md).GetUsedSpritesNonAlloc

## Declaration

```csharp
public int GetUsedSpritesNonAlloc(Sprite[] usedSprites);
```

### Parameters

| Parameter | Description |
| --- | --- |
| usedSprites | The array to be filled. |

### Returns

**int**
The number of Sprites filled.

### Description

Fills the given array with the total number of different [Sprite](Sprite.md)s used in the [Tilemap](Tilemaps.Tilemap.md) and returns the number of Sprites filled.

If the size of the given array is less than the total number of Sprites used in the Tilemap, this will try to fill the array as much as possible.
