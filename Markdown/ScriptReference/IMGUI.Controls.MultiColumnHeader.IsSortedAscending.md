---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.IsSortedAscending.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.IsSortedAscending.html"
source_sha256: 5360c5bf7037206c0d80ab50c761edf2e34378013e91cb52abfab5aa2afd907c
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).IsSortedAscending

## Declaration

```csharp
public bool IsSortedAscending(int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnIndex | Column index. |

### Returns

**bool**
True if sorted ascending.

### Description

Check the sorting order state for a column.

This function checks and returns the sorting order; true for ascending order and false for descending order. The order is preserved for each column so it can be used to sort other columns. Use [sortedColumnIndex](IMGUI.Controls.MultiColumnHeader-sortedColumnIndex.md) to check if any column is actively used for sorting. You can then use that column index to get the sorting order.
