---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.AddExpandedRows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.AddExpandedRows.html"
source_sha256: 4f51dbbc414a2109855b361a6379ab701d5bd2713cef666081d90dc4c826aa3c
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).AddExpandedRows

## Declaration

```csharp
protected void AddExpandedRows(TreeViewItem<TIdentifier> root,
IList<TreeViewItem<TIdentifier>> rows);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | Root of the TreeView. |
| rows | Rows that will be refilled using the expanded state of TreeView. |

### Description

Adds the expanded rows of the full tree to the input list. Only use this method if a full tree was built in BuildRoot.

Note that the rows list will not be cleared before adding items.  
  
Additional resources: BuildRoot, BuildRows.
