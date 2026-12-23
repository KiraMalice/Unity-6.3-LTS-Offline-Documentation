---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.CellToLocal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.CellToLocal.html"
source_sha256: 32fa37405b945cf4a28d7858dfb81655508f47b4c3c60d951f7ebfdfcfb8790d
---

# [GridLayout](GridLayout.md).CellToLocal

## Declaration

```csharp
public Vector3 CellToLocal(Vector3Int cellPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cellPosition | Cell position to convert. |

### Returns

**Vector3**
Local position of the cell position.

### Description

Converts a cell position to local position space.

```csharp
// Snap the GameObject to parent GridLayout
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GridLayout gridLayout = transform.parent.GetComponent<GridLayout>();
        Vector3Int cellPosition = gridLayout.LocalToCell(transform.localPosition);
        transform.localPosition = gridLayout.CellToLocal(cellPosition);
    }
}
```
