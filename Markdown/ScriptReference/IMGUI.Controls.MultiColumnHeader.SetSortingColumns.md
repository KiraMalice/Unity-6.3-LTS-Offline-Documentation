---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.SetSortingColumns.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.SetSortingColumns.html"
source_sha256: 70320e893c00ccd81cb483c57a000f33e8883e10b882dcf8ab9a1b0b33d58c32
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).SetSortingColumns

## Declaration

```csharp
public void SetSortingColumns(int[] columnIndices,
bool[] sortAscending);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnIndices | Column indices of the sorted columns. |
| sortAscending | Sorting order for the column indices specified. |

### Description

Sets multiple sorting columns and the associated sorting orders.

This function sets multiple sorting columns and the associated sorting orders. The first entry is the primary sorted column. It also triggers the [sortingChanged](IMGUI.Controls.MultiColumnHeader-sortingChanged.md) event if the sorting state changes. You can input two empty arrays to clear the sorting columns so no sorting would happen.  
  
Additional resources: [SetSorting](IMGUI.Controls.MultiColumnHeader.SetSorting.md).
