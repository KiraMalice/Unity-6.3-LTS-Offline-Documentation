---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.BoxFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.BoxFill.html"
source_sha256: aae274e85cb16c8c1819940081f44c090fa920b81bdccf3743a0c9fa34215e07
---

# [Tilemap](Tilemaps.Tilemap.md).BoxFill

## Declaration

```csharp
public void BoxFill(Vector3Int position,
Tilemaps.TileBase tile,
int startX,
int startY,
int endX,
int endY);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |
| tile | [Tile](Tilemaps.Tile.md) to place. |
| startX | The minimum X coordinate limit to fill to. |
| startY | The minimum Y coordinate limit to fill to. |
| endX | The maximum X coordinate limit to fill to. |
| endY | The maximum Y coordinate limit to fill to. |

### Description

Does a box fill with the given [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). Starts from given coordinates and fills the limits from start to end (inclusive).

If the limits are larger than the Tilemap bounds, the limits will be capped to the Tilemap bounds. Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
