---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.GetCustomRowHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.GetCustomRowHeight.html"
source_sha256: 348f79bbcf09db03b5748a94152b9b0a48ce8a3728185c4d4cea99113d1a86b8
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).GetCustomRowHeight

## Declaration

```csharp
Obsolete 


protected float GetCustomRowHeight(int row,
TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| row | Row index. |
| item | Item for given row. |

### Returns

**float**
Height of row.

### Description

Override to control individual row heights.

Override this method if custom row rects are needed for each row in the TreeView, for example if you have content that can vary in height depending on the content.
This method is called internally by the TreeView for each row after BuildRows have been called. If this method is not overridden then the `rowHeight` property is used for all rows.  
  
This method should only be overridden if row heights can differ; if all rows have same height then use the `rowHeight` property as this is more performant for large data sets.  
  
The heights returned by this method are cached. To update the cache call [RefreshCustomRowHeights](UIElements.TreeView.RefreshCustomRowHeights.md).
