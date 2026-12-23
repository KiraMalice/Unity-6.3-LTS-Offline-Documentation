---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.MoveEnd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.MoveEnd.html"
source_sha256: 4cce51adf63c540cebbe2ce61f619bdaf53cba0b14ca35e6fcbef580bcc00e27
---

# [GridBrushBase](GridBrushBase.md).MoveEnd

## Declaration

```csharp
public void MoveEnd(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Layers affected by the move operation. |
| brushTarget | Target of the move operation. By default the currently selected GameObject. |
| grid | [Grid](Grid.md) used for layout. |

### Description

MoveEnd is called when user has ended the move of the area previously selected with the selection marquee.

See also: [GridBrushBase.MoveStart](GridBrushBase.MoveStart.md), [GridBrushBase.Move](GridBrushBase.Move.md) and [GridBrushBase.Select](GridBrushBase.Select.md).
