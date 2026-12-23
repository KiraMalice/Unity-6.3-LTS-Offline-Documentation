---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.SetSorting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.SetSorting.html"
source_sha256: 825f180fd4de0334522c7b529d0d15e5ea80588508d73d13a5e1862f628f006d
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).SetSorting

## Declaration

```csharp
public void SetSorting(int columnIndex,
bool sortAscending);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnIndex | Column to sort. |
| sortAscending | Sorting order for the column specified. |

### Description

Sets the primary sorting column and its sorting order.

This function sets the primary sorting column and its sorting order. It also triggers the [sortingChanged](IMGUI.Controls.MultiColumnHeader-sortingChanged.md) event if the sorting state changes. You can set the columnIndex to -1 to clear the sort.  
  
Additional resources: [SetSortingColumns](IMGUI.Controls.MultiColumnHeader.SetSortingColumns.md), [sortedColumnIndex](IMGUI.Controls.MultiColumnHeader-sortedColumnIndex.md) and [IsSortedAscending](IMGUI.Controls.MultiColumnHeader.IsSortedAscending.md).g.
