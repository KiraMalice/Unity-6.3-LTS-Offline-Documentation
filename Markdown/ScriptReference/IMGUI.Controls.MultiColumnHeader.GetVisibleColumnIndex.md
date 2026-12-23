---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.GetVisibleColumnIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.GetVisibleColumnIndex.html"
source_sha256: ccc13cbfdafe17be23569bab3067b5e3dc76d17ee84c984f9760b3f02a3418f4
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).GetVisibleColumnIndex

## Declaration

```csharp
public int GetVisibleColumnIndex(int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnIndex | Column index. |

### Returns

**int**
Visible column index.

### Description

Convert from column index to visible column index.

Columns can be hidden so to get the visible column index from a column index use this method. The 'column index' refers to the index into the [MultiColumnHeaderState.columns](IMGUI.Controls.MultiColumnHeaderState-columns.md) array. The 'visible column index' refers to the currently visible columns shown in the MultiColumnHeader [MultiColumnHeaderState.visibleColumns](IMGUI.Controls.MultiColumnHeaderState-visibleColumns.md).
