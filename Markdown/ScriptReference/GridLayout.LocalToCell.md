---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.LocalToCell.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.LocalToCell.html"
source_sha256: 2411014b16ce79a8b80cb5f0df3d7df3cf9cb874df57e13eeae123bf308bb1ca
---

# [GridLayout](GridLayout.md).LocalToCell

## Declaration

```csharp
public Vector3Int LocalToCell(Vector3 localPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPosition | Local Position to convert. |

### Returns

**Vector3Int**
Cell position of the local position.

### Description

Converts a local position to cell position.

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
