---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.InsertCells.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.InsertCells.html"
source_sha256: 8cefd3e86d55561c85617a13aab4fe77b280e9f2dd49b305676eb29b98982278
---

# [Tilemap](Tilemaps.Tilemap.md).InsertCells

## Declaration

```csharp
public void InsertCells(Vector3Int position,
Vector3Int insertCells);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The target position to insert at. |
| insertCells | The number of columns, rows or layers of cells to insert. |

### Description

Inserts cells into the [Tilemap](Tilemaps.Tilemap.md).

---

## Declaration

```csharp
public void InsertCells(Vector3Int position,
int numColumns,
int numRows,
int numLayers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The target position to insert at. |
| numColumns | The number of columns to insert. |
| numRows | The number of rows to insert. |
| numLayers | The number of layers of cells to insert. |

### Description

Inserts cells into the [Tilemap](Tilemaps.Tilemap.md).
