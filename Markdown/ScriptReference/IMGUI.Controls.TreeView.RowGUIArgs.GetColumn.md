---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs.GetColumn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs.GetColumn.html"
source_sha256: 682f439bb1323ca4eac1c467a26b40c5c7b031637b7ab5dbb7faac662b9d90f4
---

**Method group is Obsolete**

# [TreeView.RowGUIArgs](IMGUI.Controls.TreeView.RowGUIArgs.md).GetColumn

## Declaration

```csharp
Obsolete 


public int GetColumn(int visibleColumnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visibleColumnIndex | This index is the index into the current visible columns. |

### Returns

**int**
Column index into the columns array in [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).

### Description

If using a MultiColumnHeader for the TreeView this method can be used to convert an index from the visible columns list to a index into the actual columns in the [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md).

Note that columns can be hidden by using the context menu of the MultiColumnHeader.  
  
Additional resources: TreeView.RowGUIArgs.GetCellRect.
