---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.CanChangeExpandedState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.CanChangeExpandedState.html"
source_sha256: 0350af288c9efafc42a8c3aa23a69098ff67c8257a368888abb0747afc8af551
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).CanChangeExpandedState

## Declaration

```csharp
Obsolete 


protected bool CanChangeExpandedState(TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be expanded/collapsed. |

### Description

Override this method to control whether an item can be expanded or collapsed by key or mouse.

If this method returns false the foldout arrow for an item will not be shown.
Default behavior: if a search is active this method returns false (for search results, no foldout is required since the the results are shown as a flat list). If no search is active then by default it returns true if the item has any children, and false if it has no children.
