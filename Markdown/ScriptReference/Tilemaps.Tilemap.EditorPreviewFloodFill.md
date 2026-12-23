---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.EditorPreviewFloodFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.EditorPreviewFloodFill.html"
source_sha256: 8a1ab19bee98a58f3d9698cd3df9cfe608ceeebd2dabaa10c92b826d55b0e030
---

# [Tilemap](Tilemaps.Tilemap.md).EditorPreviewFloodFill

## Declaration

```csharp
public void EditorPreviewFloodFill(Vector3Int position,
Tilemaps.TileBase tile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Start position of the flood fill on the [Tilemap](Tilemaps.Tilemap.md). |
| tile | [TileBase](Tilemaps.TileBase.md) to place. |

### Description

Does an editor preview of a flood fill with the given [Tile](Tilemaps.Tile.md) to place. on the [Tilemap](Tilemaps.Tilemap.md) starting from the given coordinates.

The editor preview is used for previewing possible additions to the [Tilemap](Tilemaps.Tilemap.md). Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
