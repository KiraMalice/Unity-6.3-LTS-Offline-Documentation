---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CanChangeExpandedState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CanChangeExpandedState.html"
source_sha256: 8ca675b8acbf2edf5ca033f35f3b2416d1d73ece1fcb3976668f3a2940b89457
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CanChangeExpandedState

## Declaration

```csharp
protected bool CanChangeExpandedState(TreeViewItem<TIdentifier> item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be expanded/collapsed. |

### Description

Override this method to control whether an item can be expanded or collapsed by key or mouse.

If this method returns false the foldout arrow for an item will not be shown.
Default behavior: if a search is active this method returns false (for search results, no foldout is required since the the results are shown as a flat list). If no search is active then by default it returns true if the item has any children, and false if it has no children.
