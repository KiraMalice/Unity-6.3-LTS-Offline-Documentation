---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetCellCenterLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetCellCenterLocal.html"
source_sha256: cc7e3644f15a787f4a7df04b2b2e53c37f0e79d2ccf9b3ddb7c0bd5edfcfa705
---

# [Tilemap](Tilemaps.Tilemap.md).GetCellCenterLocal

## Declaration

```csharp
public Vector3 GetCellCenterLocal(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Grid cell position. |

### Returns

**Vector3**
Returns the center of the cell transformed into local space coordinates.

### Description

Gets the logical center coordinate of a [Grid](Grid.md) cell in local space. The logical center for a cell of the [Tilemap](Tilemaps.Tilemap.md) is defined by the Tile Anchor of the Tilemap.

In a rectangular grid layout, a call to [GridLayout.CellToLocal](GridLayout.CellToLocal.md) with [Vector3Int](Vector3Int.md) parameter, returns a [Vector3](Vector3.md) coordinate that represents the bottom-left of the cell. While mathematically correct, you may prefer the center of the cell, for example when instantiating a GameObject into the grid.

```csharp
// Snap the GameObject to parent Tilemap center of cell
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Tilemap tilemap = transform.parent.GetComponent<Tilemap>();
        Vector3Int cellPosition = tilemap.LocalToCell(transform.localPosition);
        transform.localPosition = tilemap.GetCellCenterLocal(cellPosition);
    }
}
```
