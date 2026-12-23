---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState-sortedColumns.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState-sortedColumns.html"
source_sha256: 337300d466ecb2188b5ecbe3473f004c9d29699899a8c76665a925302e5b80c1
---

# [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).sortedColumns

## Declaration

```csharp
public int[] sortedColumns;
```

### Description

The array of column indices for multiple column sorting.

Use this array to sort your data by multiple columns. The first entry in the array is the primary sorted column. The sorting order for a column index can be determined by using the [MultiColumnHeader.IsSortedAscending](IMGUI.Controls.MultiColumnHeader.IsSortedAscending.md).  
  
Additional resources: [maximumNumberOfSortedColumns](IMGUI.Controls.MultiColumnHeaderState-maximumNumberOfSortedColumns.md), [sortedColumnIndex](IMGUI.Controls.MultiColumnHeaderState-sortedColumnIndex.md).
