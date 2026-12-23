---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.Pick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.Pick.html"
source_sha256: 304cc36918ccfa325f4a0d84a2bf0cfd53868ad32021cff79c9097bbbbf04849
---

# [GridBrushBase](GridBrushBase.md).Pick

## Declaration

```csharp
public void Pick(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt position,
Vector3Int pivot);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grid | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the paint operation. By default the currently selected GameObject. |
| position | The coordinates of the cells to paint data from. |
| pivot | Pivot of the picking brush. |

### Description

Picks data from a grid given the coordinates of the cells.
