---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.LocalToCellInterpolated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.LocalToCellInterpolated.html"
source_sha256: d2b22b684678994a1b8277bc7eedc9f9e3f98671de9f78a249f5cbd05021b2df
---

# [GridLayout](GridLayout.md).LocalToCellInterpolated

## Declaration

```csharp
public Vector3 LocalToCellInterpolated(Vector3 localPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPosition | Local Position to convert. |

### Returns

**Vector3**
Interpolated cell position of the local position.

### Description

Converts a local position to cell position.

Returns the interpolated cell position in floats, rather than the exact cell position.

```csharp
// Move GameObject left by 1/4th of cell width of parent GridLayout
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GridLayout gridLayout = transform.parent.GetComponent<GridLayout>();
        Vector3 cellPosition = gridLayout.LocalToCellInterpolated(transform.localPosition);
        cellPosition += Vector3.left * 0.25f;
        transform.localPosition = gridLayout.CellToLocalInterpolated(cellPosition);
    }
}
```
