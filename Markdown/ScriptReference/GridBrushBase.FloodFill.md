---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.FloodFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.FloodFill.html"
source_sha256: cc182760d9b03237a770b4bfca86382337b4156439c852bc0746d7ee5a6f89aa
---

# [GridBrushBase](GridBrushBase.md).FloodFill

## Declaration

```csharp
public void FloodFill(GridLayout gridLayout,
GameObject brushTarget,
Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gridLayout | [Grid](Grid.md) used for layout. |
| brushTarget | Targets of flood fill operation. By default the currently selected GameObject. |
| position | Starting position of the flood fill. |

### Description

Flood fills data onto a grid given the starting coordinates of the cell.

Flood fill all the cells that are logically connected with the starting position.
