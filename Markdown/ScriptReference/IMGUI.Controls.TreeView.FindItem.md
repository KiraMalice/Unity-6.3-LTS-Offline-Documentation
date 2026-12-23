---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.FindItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.FindItem.html"
source_sha256: b9d65ad4d4569a5088f535a83493886d9e185f760314271e0dda4c40d439287f
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).FindItem

## Declaration

```csharp
Obsolete 


protected TreeViewItem FindItem(int id,
TreeViewItem searchFromThisItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Find the TreeViewItem with this ID. |
| searchFromThisItem | Sets the search to start from an item. Use 'rootItem' to search the entire tree. |

### Returns

**TreeViewItem**
This search method returns the TreeViewItem found and returns null if not found.

### Description

Finds a TreeViewItem by an ID.

Set the searchFromThisItem parameter to 'rootItem' to search the entire tree.
