---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.BoxErase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.BoxErase.html"
source_sha256: 5a414a972c3ab8501c16d4722f5fccc7e1c3d0e9c1659de98074b76c44afc70d
---

# [GridBrushBase](GridBrushBase.md).BoxErase

## Declaration

```csharp
public void BoxErase(GridLayout gridLayout,
GameObject brushTarget,
BoundsInt position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gridLayout | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the erase operation. By default the currently selected GameObject. |
| position | The bounds to erase data from. |

### Description

Erases data on a grid within the given bounds.
