---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.FindItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.FindItem.html"
source_sha256: 8fde25352d30364b53ba02abdbffb92549c2589552f57ccd3b44fa5ea05f55cc
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).FindItem

## Declaration

```csharp
protected TreeViewItem<TIdentifier> FindItem(TIdentifier id,
TreeViewItem<TIdentifier> searchFromThisItem);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Find the TreeViewItem with this ID. |
| searchFromThisItem | Sets the search to start from an item. Use 'rootItem' to search the entire tree. |

### Returns

**TreeViewItem<TIdentifier>**
This search method returns the TreeViewItem found and returns null if not found.

### Description

Finds a TreeViewItem by an ID.

Set the searchFromThisItem parameter to 'rootItem' to search the entire tree.
