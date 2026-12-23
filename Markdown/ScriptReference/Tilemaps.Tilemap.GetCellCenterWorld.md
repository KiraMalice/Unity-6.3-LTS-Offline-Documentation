---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetCellCenterWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetCellCenterWorld.html"
source_sha256: 40f7ba6d1cee614aa24f4db2a56c362805c763cbeb222e80c199192cfc9e534b
---

# [Tilemap](Tilemaps.Tilemap.md).GetCellCenterWorld

## Declaration

```csharp
public Vector3 GetCellCenterWorld(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Grid cell position. |

### Returns

**Vector3**
Returns the center of the cell transformed into world space coordinates.

### Description

Gets the logical center coordinate of a [Grid](Grid.md) cell in world space. The logical center for a cell of the [Tilemap](Tilemaps.Tilemap.md) is defined by the Tile Anchor of the Tilemap.

In a rectangular grid layout, a call to [GridLayout.CellToWorld](GridLayout.CellToWorld.md) with [Vector3Int](Vector3Int.md) parameter returns a [Vector3](Vector3.md) coordinate that represents the lower left of the cell. This is mathematically correct, but in certain cases such as when instantiating a GameObject into the grid, you may prefer the center of the cell instead.

```csharp
// Snap the GameObject to parent Tilemap center of cell
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Tilemap tilemap = transform.parent.GetComponent<Tilemap>();
        Vector3Int cellPosition = tilemap.WorldToCell(transform.position);
        transform.position = tilemap.GetCellCenterWorld(cellPosition);
    }
}
```
