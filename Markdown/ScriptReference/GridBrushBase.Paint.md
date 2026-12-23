---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.Paint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.Paint.html"
source_sha256: 20d77ce47bb259529847ad2f7c79aa265ca82dd5241f1611aaa6f464333f73fc
---

# [GridBrushBase](GridBrushBase.md).Paint

## Declaration

```csharp
public void Paint(GridLayout gridLayout,
GameObject brushTarget,
Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grid | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the paint operation. By default the currently selected GameObject. |
| position | The coordinates of the cell to paint data to. |

### Description

Paints data into a grid within the given bounds.
