---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Grid.GetCellCenterWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Grid.GetCellCenterWorld.html"
source_sha256: 5141593533c389ed17cd8bf1a08155034d7bd6f22e7b7ad10fdf10ecfa1acd97
---

# [Grid](Grid.md).GetCellCenterWorld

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
Center of the cell transformed into world space coordinates.

### Description

Get the logical center coordinate of a grid cell in world space.

In a rectangular grid layout, a call to [GridLayout.CellToWorld](GridLayout.CellToWorld.md) with [Vector3Int](Vector3Int.md) parameter, returns a [Vector3](Vector3.md) coordinate that represents the bottom-left of the cell. This is mathematically correct, but when for example instantiating a GameObject into the grid, you often prefer the center of the cell instead.

```csharp
// Snap the GameObject to parent Grid center of cell
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Grid grid = transform.parent.GetComponent<Grid>();
        Vector3Int cellPosition = grid.WorldToCell(transform.position);
        transform.position = grid.GetCellCenterWorld(cellPosition);
    }
}
```
