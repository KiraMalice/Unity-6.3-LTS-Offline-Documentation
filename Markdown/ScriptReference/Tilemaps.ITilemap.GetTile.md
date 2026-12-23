---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.ITilemap.GetTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.ITilemap.GetTile.html"
source_sha256: 0e128788c360a394da3507823a6536d821ef59304c0d70a3c8ce8a7895b5eecc
---

# [ITilemap](Tilemaps.ITilemap.md).GetTile

## Declaration

```csharp
public Tilemaps.TileBase GetTile(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**TileBase**
[Tile](Tilemaps.Tile.md) placed at the cell.

### Description

Gets the [Tile](Tilemaps.Tile.md) at the given XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Use this method to get the [Tile](../Manual/Tilemap-ScriptableTiles-TileBase.md) at the given XYZ coordinates of a cell in the [Tilemap](../Manual/class-Tilemap.md).

---

## Declaration

```csharp
public T GetTile(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**T**
[Tile](Tilemaps.Tile.md) of type T placed at the cell.

### Description

Gets the [Tile](Tilemaps.Tile.md) of type T at the given XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Use this method to get the [Tile of type T](../Manual/Tilemap-ScriptableTiles-TileBase.md) at the given XYZ coordinates of a cell in the [Tilemap](../Manual/class-Tilemap.md).
