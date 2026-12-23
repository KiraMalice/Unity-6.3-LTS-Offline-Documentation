---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.WorldToCell.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.WorldToCell.html"
source_sha256: b45b0cf1555560b7b3618d3a75555b5f2c2e379be8d7ea8b9f4f7b537b2c29cf
---

# [GridLayout](GridLayout.md).WorldToCell

## Declaration

```csharp
public Vector3Int WorldToCell(Vector3 worldPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| worldPosition | World Position to convert. |

### Returns

**Vector3Int**
Cell position of the world position.

### Description

Converts a world position to cell position.

A [GridLayout](GridLayout.md) has no bounds. Cells extend infinitely in every direction from the origin, so any world position maps to the cell that contains it.

```csharp
// Snap the GameObject to parent GridLayout
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GridLayout gridLayout = transform.parent.GetComponentInParent<GridLayout>();
        Vector3Int cellPosition = gridLayout.WorldToCell(transform.position);
        transform.position = gridLayout.CellToWorld(cellPosition);
    }
}
```
