---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.CellToLocalInterpolated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.CellToLocalInterpolated.html"
source_sha256: fd29d646e228b2d7aee03be5bcca71183a4c8fa5873484d05f05b4cd750f763e
---

# [GridLayout](GridLayout.md).CellToLocalInterpolated

## Declaration

```csharp
public Vector3 CellToLocalInterpolated(Vector3 cellPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cellPosition | Interpolated cell position to convert. |

### Returns

**Vector3**
Local position of the cell position.

### Description

Converts an interpolated cell position in floats to local position space.

Returns the local position in floats.

```csharp
// Snap the GameObject to parent GridLayout center of cell
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GridLayout gridLayout = transform.parent.GetComponent<GridLayout>();
        Vector3Int cellPosition = gridLayout.LocalToCell(transform.localPosition);
        transform.localPosition = gridLayout.CellToLocalInterpolated(cellPosition + new Vector3(.5f, .5f, .5f));
    }
}
```
