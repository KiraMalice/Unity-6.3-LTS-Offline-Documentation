---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.ColumnHeaderClicked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.ColumnHeaderClicked.html"
source_sha256: 782eaa04bf17f3ab07641e7d19709de213cd4c9dad1b42508fe8796340093225
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).ColumnHeaderClicked

## Declaration

```csharp
protected void ColumnHeaderClicked(IMGUI.Controls.MultiColumnHeaderState.Column column,
int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| column | Column clicked. |
| columnIndex | Column index clicked. |

### Description

Override to customize the behavior when clicking a column header.

The default behavior toggles the [MultiColumnHeaderState.Column.sortedAscending](IMGUI.Controls.MultiColumnHeaderState.Column-sortedAscending.md) property for the column and calls [OnSortingChanged](IMGUI.Controls.MultiColumnHeader.OnSortingChanged.md) which in turns dispatches the [sortingChanged](IMGUI.Controls.MultiColumnHeader-sortingChanged.md) event.  
  
Call base.ColumnHeaderClicked to ensure default handling.
