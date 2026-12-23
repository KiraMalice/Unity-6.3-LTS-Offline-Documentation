---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.DeleteCells.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.DeleteCells.html"
source_sha256: 48c7596dd27886ed59fff71c7b0108814508c3ea424f30233ba616f4d2831599
---

# [Tilemap](Tilemaps.Tilemap.md).DeleteCells

## Declaration

```csharp
public void DeleteCells(Vector3Int position,
Vector3Int deleteCells);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The target position to remove from. |
| deleteCells | The number of columns, rows and layers of cells to remove. |

### Description

Removes cells from within the [Tilemap](Tilemaps.Tilemap.md)'s bounds.

---

## Declaration

```csharp
public void DeleteCells(Vector3Int position,
int numColumns,
int numRows,
int numLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Target position to delete from. |
| numColumns | The number of columns to remove. |
| numRows | The number of rows to remove. |
| numLayers | The number of layers of cells to remove. |

### Description

Removes cells from within the [Tilemap](Tilemaps.Tilemap.md)'s bounds.
