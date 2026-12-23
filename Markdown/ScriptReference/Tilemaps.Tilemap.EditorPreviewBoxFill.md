---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.EditorPreviewBoxFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.EditorPreviewBoxFill.html"
source_sha256: 4cc4b2536217bef43b980f4e68e8bc1c4dba2f176af80996a2ef245dc23eecc8
---

# [Tilemap](Tilemaps.Tilemap.md).EditorPreviewBoxFill

## Declaration

```csharp
public void EditorPreviewBoxFill(Vector3Int position,
Object tile,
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
| startX | The start X coordinate limit to fill to. |
| startY | The start Y coordinate limit to fill to. |
| endX | The ending X coordinate limit to fill to. |
| endY | The ending Y coordinate limit to fill to. |

### Description

Does an editor preview of a box fill with the given [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). Starts from given coordinates and fills the limits from start to end (inclusive).

The editor preview is used for previewing possible additions to the [Tilemap](Tilemaps.Tilemap.md). Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
