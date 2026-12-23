---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetEditorPreviewTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetEditorPreviewTile.html"
source_sha256: 3d6971413960af5b99083e9b6be36b2866917ddbf6cd0c26ca176a408c8a65fe
---

# [Tilemap](Tilemaps.Tilemap.md).SetEditorPreviewTile

## Declaration

```csharp
public void SetEditorPreviewTile(Vector3Int position,
Tilemaps.TileBase tile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the editor preview Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tile | The editor preview [Tile](Tilemaps.Tile.md) to be placed the cell. |

### Description

Sets an editor preview [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

The editor preview Tile is used for previewing possible additions to the [Tilemap](../Manual/class-Tilemap.md).
