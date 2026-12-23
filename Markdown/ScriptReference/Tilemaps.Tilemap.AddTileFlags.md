---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.AddTileFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.AddTileFlags.html"
source_sha256: 55ad5a8bf44b47b1beff60b41ddb26027510c6f090066ed02b9d6cb774d0bb2d
---

# [Tilemap](Tilemaps.Tilemap.md).AddTileFlags

## Declaration

```csharp
public void AddTileFlags(Vector3Int position,
Tilemaps.TileFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| flags | [TileFlags](Tilemaps.TileFlags.md) to add (with bitwise or) onto the flags provided by [Tile](Tilemaps.Tile.md).[TileBase](Tilemaps.TileBase.md). |

### Description

Adds the [TileFlags](Tilemaps.TileFlags.md) onto the [Tile](Tilemaps.Tile.md) at the given position.
