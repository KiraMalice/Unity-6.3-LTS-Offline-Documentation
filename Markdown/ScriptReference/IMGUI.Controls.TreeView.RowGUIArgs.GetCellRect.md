---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs.GetCellRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs.GetCellRect.html"
source_sha256: a4e0791d6ddb6de32df6da45778a066690b3e5210207d74e0f4cebaea6525383
---

**Method group is Obsolete**

# [TreeView.RowGUIArgs](IMGUI.Controls.TreeView.RowGUIArgs.md).GetCellRect

## Declaration

```csharp
Obsolete 


public Rect GetCellRect(int visibleColumnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visibleColumnIndex | Index into the list of visible columns of the multi column header. |

### Returns

**Rect**
Cell rect defined by the intersection between the row rect and the rect of the visible column.

### Description

If using a MultiColumnHeader for the TreeView this method can be used to get the cell rects of a row using the visible columns of the MultiColumnHeader.

Note the returned cell rect is affected by the TreeView.cellMargin value.  
  
Additional resources: [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md), TreeView.RowGUI, TreeView.RowGUIArgs.GetNumVisibleColumns, TreeView.RowGUIArgs.GetColumn.
