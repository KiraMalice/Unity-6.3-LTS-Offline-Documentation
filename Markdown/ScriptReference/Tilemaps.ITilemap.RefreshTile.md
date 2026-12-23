---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.ITilemap.RefreshTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.ITilemap.RefreshTile.html"
source_sha256: a93f36eaf9f3b8d1023f5ef9fad1a95f3482608d5c7bd23ee60e64cb14307286
---

# [ITilemap](Tilemaps.ITilemap.md).RefreshTile

## Declaration

```csharp
public void RefreshTile(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Description

Refreshes a Tile at the given XYZ coordinates of a cell in the :Tilemap.

The [Tilemap](../Manual/class-Tilemap.md) will retrieve the rendering data, animation data and other data for the [Tile](../Manual/Tilemap-ScriptableTiles-TileBase.md) and update all relevant components.
