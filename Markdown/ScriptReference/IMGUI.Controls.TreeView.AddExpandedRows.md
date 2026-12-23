---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.AddExpandedRows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.AddExpandedRows.html"
source_sha256: 11cf569aa4e75cd0023ee2a28de811441ef88360eebc02a367ca307f29b21d11
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).AddExpandedRows

## Declaration

```csharp
Obsolete 


protected void AddExpandedRows(TreeViewItem root,
IList<TreeViewItem> rows);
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
