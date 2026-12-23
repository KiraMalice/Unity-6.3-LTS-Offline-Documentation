---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.Move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.Move.html"
source_sha256: 62c88b3514e55a167f320c51e388c0d0135ddffe0d995d1bf0bbe33a9fad8554
---

# [GridBrushBase](GridBrushBase.md).Move

## Declaration

```csharp
public void Move(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt from,
BoundsInt to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grid | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the move operation. By default the currently selected GameObject. |
| from | Source bounds of the move. |
| to | Target bounds of the move. |

### Description

Move is called when user moves the area previously selected with the selection marquee.

See also: [GridBrushBase.MoveStart](GridBrushBase.MoveStart.md), [GridBrushBase.MoveEnd](GridBrushBase.MoveEnd.md) and [GridBrushBase.Select](GridBrushBase.Select.md).
