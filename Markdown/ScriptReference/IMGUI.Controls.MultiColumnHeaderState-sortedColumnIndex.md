---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState-sortedColumnIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState-sortedColumnIndex.html"
source_sha256: 75b4756c573d766a42c8dddfd5d28a3f5e08ae4df982271a637c07f21760836e
---

# [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).sortedColumnIndex

## Declaration

```csharp
public int sortedColumnIndex;
```

### Description

This property holds the index to the primary sorted column.

This property holds the index to the primary sorted column with the default value of -1 (no sorting).  
  
Use the [sortedColumns](IMGUI.Controls.MultiColumnHeaderState-sortedColumns.md) array which contains the history of the most recent sorted columns, to sort multiple columns. The first entry in that array is the primary sorted column.
