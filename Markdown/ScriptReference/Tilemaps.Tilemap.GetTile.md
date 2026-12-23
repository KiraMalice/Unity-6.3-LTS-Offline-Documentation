---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetTile.html"
source_sha256: 466f91a616a47ee366662437697a2922eeeaf2084cac9da6c748b1f4e8133f38
---

# [Tilemap](Tilemaps.Tilemap.md).GetTile

## Declaration

```csharp
public Tilemaps.TileBase GetTile(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**TileBase**
[TileBase](Tilemaps.TileBase.md) placed at the cell.

### Description

Gets the [Tile](Tilemaps.Tile.md) at the given XYZ coordinates of a cell in the Tilemap.

Use this method to get the [Tile](../Manual/Tilemap-ScriptableTiles-TileBase.md) at the given XYZ coordinates of a cell in the [Tilemap](../Manual/class-Tilemap.md).

---

## Declaration

```csharp
public T GetTile(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**T**
[Tile of type T](Tilemaps.TileBase.md) placed at the cell.

### Description

Gets the [Tile](Tilemaps.Tile.md) of type T at the given XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Use this method to get the [Tile of type T](../Manual/Tilemap-ScriptableTiles-TileBase.md) at the given XYZ coordinates of a cell in the [Tilemap](../Manual/class-Tilemap.md).
