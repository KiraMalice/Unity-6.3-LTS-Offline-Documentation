---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.BoxFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.BoxFill.html"
source_sha256: b180d4dcf4883ca22a5a77ac1f785517d1bda69df9565d57d13775799b15afa4
---

# [GridBrushBase](GridBrushBase.md).BoxFill

## Declaration

```csharp
public void BoxFill(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gridLayout | [Grid](Grid.md) used for layout. |
| brushTarget | Target of box fill operation. By default the currently selected GameObject. |
| position | The bounds to box fill data to. |

### Description

Box fills tiles and GameObjects into given bounds within the selected layers.
