---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.AddTileAnimationFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.AddTileAnimationFlags.html"
source_sha256: d5641c16891e5358e63561466a79e573b00174b7986c0fc979909db071a7eb18
---

# [Tilemap](Tilemaps.Tilemap.md).AddTileAnimationFlags

## Declaration

```csharp
public void AddTileAnimationFlags(Vector3Int position,
Tilemaps.TileAnimationFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| flags | [TileAnimationFlags](Tilemaps.TileAnimationFlags.md) to add with bitwise OR (`|`) onto the flags provided by [Tile](Tilemaps.Tile.md).[TileBase](Tilemaps.TileBase.md). |

### Description

Adds the [TileAnimationFlags](Tilemaps.TileAnimationFlags.md) onto the [Tile](Tilemaps.Tile.md) at the given position.
