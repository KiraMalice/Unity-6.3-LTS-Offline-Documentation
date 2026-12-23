---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.Erase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.Erase.html"
source_sha256: ac43ede3c16f85124135741b0476ee0ad631ddcafede9fb7f47756556a780096
---

# [GridBrushBase](GridBrushBase.md).Erase

## Declaration

```csharp
public void Erase(GridLayout gridLayout,
GameObject brushTarget,
Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| grid | [Grid](Grid.md) used for layout. |
| brushTarget | Target of the erase operation. By default the currently selected GameObject. |
| position | The coordinates of the cell to erase data from. |

### Description

Erases data on a grid within the given bounds.
