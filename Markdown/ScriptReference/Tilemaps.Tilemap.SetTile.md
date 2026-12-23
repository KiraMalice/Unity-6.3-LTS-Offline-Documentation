---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetTile.html"
source_sha256: 42e91d3e7e93cf9068d52cd1706e528dcab87ce142c60afb46f8ab97836f0749
---

# [Tilemap](Tilemaps.Tilemap.md).SetTile

## Declaration

```csharp
public void SetTile(Vector3Int position,
Tilemaps.TileBase tile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tile | The [Tile](Tilemaps.Tile.md) to be placed in the cell. |

### Description

Sets a [Tile](Tilemaps.Tile.md) at the given XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.

---

## Declaration

```csharp
public void SetTile(Tilemaps.TileChangeData tileChangeData,
bool ignoreLockFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileChangeData | The [Tile](Tilemaps.Tile.md) with additional properties to be placed in the cell. |
| ignoreLockFlags | Whether to ignore Lock Flags set in the Tile's TileFlags when applying Color and Transform changes from [TileChangeData](Tilemaps.TileChangeData.md). |

### Description

Sets a [Tile](Tilemaps.Tile.md) with additional properties at the given XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
