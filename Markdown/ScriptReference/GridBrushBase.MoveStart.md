---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.MoveStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.MoveStart.html"
source_sha256: e2dcc946af6ec697f0234b1d7a4f8274610f5ae953a89e2b4d788e8ecb125b33
---

# [GridBrushBase](GridBrushBase.md).MoveStart

## Declaration

```csharp
public void MoveStart(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grid | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the move operation. By default the currently selected GameObject. |
| position | Position where the move operation has started. |

### Description

MoveEnd is called when user starts moving the area previously selected with the selection marquee.

See also: [GridBrushBase.Move](GridBrushBase.Move.md), [GridBrushBase.MoveEnd](GridBrushBase.MoveEnd.md) and [GridBrushBase.Select](GridBrushBase.Select.md).
