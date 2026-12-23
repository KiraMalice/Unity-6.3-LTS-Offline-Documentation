---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.CellToWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.CellToWorld.html"
source_sha256: 7d15f0c89d7a329b65c88ea2b6455817a94e7a56834fdf3dfe29cffaa97bd1b7
---

# [GridLayout](GridLayout.md).CellToWorld

## Declaration

```csharp
public Vector3 CellToWorld(Vector3Int cellPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cellPosition | Cell position to convert. |

### Returns

**Vector3**
World position of the cell position.

### Description

Converts a cell position to world position space.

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
