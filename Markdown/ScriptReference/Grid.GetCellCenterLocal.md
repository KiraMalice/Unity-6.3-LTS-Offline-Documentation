---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Grid.GetCellCenterLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Grid.GetCellCenterLocal.html"
source_sha256: 53717a7f362924c78ad60ab5469fbddf71cf089e746e78a47213a1419ced156f
---

# [Grid](Grid.md).GetCellCenterLocal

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
Center of the cell transformed into local space coordinates.

### Description

Get the logical center coordinate of a grid cell in local space.

In a rectangular grid layout, a call to [GridLayout.CellToLocal](GridLayout.CellToLocal.md) with [Vector3Int](Vector3Int.md) parameter, returns a [Vector3](Vector3.md) coordinate that represents the bottom-left of the cell. This is mathematically correct, but when for example instantiating a GameObject into the grid, you often prefer the center of the cell instead.

```csharp
// Snap the GameObject to parent Grid center of cell
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Grid grid = transform.parent.GetComponent<Grid>();
        Vector3Int cellPosition = grid.LocalToCell(transform.localPosition);
        transform.localPosition = grid.GetCellCenterLocal(cellPosition);
    }
}
```
