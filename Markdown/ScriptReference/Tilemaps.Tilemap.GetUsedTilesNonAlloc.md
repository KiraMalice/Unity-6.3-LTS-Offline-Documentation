---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetUsedTilesNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetUsedTilesNonAlloc.html"
source_sha256: 3efd747e6ded6c68a2d6fb8e3cd34f0124e30229b4a60b913949cb42970987c8
---

# [Tilemap](Tilemaps.Tilemap.md).GetUsedTilesNonAlloc

## Declaration

```csharp
public int GetUsedTilesNonAlloc(TileBase[] usedTiles);
```

### Parameters

| Parameter | Description |
| --- | --- |
| usedTiles | The array to be filled. |

### Returns

**int**
The number of Tiles filled.

### Description

Fills the given array with the total number of different [Tile](Tilemaps.Tile.md)s used in the [Tilemap](Tilemaps.Tilemap.md) and returns the number of [Tile](Tilemaps.Tile.md)s filled.

If the size of the given array is less than the total number of Tiles used in the Tilemap, this will try to fill the array as much as possible. Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
