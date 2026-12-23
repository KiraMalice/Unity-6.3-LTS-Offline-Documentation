---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tile.GetTileData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tile.GetTileData.html"
source_sha256: ed96b96d201ce6d93d2d70d61de7e69e7827efb6528e818b05a851b085fd4cf4
---

# [Tile](Tilemaps.Tile.md).GetTileData

## Declaration

```csharp
public void GetTileData(Vector3Int position,
Tilemaps.ITilemap tilemap,
ref Tilemaps.TileData tileData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tilemap | The [Tilemap](Tilemaps.Tilemap.md) the tile is present on. |
| tileData | Data to render the tile. This is filled with [Tile](Tilemaps.Tile.md), [Tile.color](Tilemaps.Tile-color.md) and [Tile.transform](Tilemaps.Tile-transform.md). |

### Returns

**void**
Whether the call was successful. This returns true for [Tile](Tilemaps.Tile.md).

### Description

Retrieves the tile rendering data for the [Tile](Tilemaps.Tile.md).
