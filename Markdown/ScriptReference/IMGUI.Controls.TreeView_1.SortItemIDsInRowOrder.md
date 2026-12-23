---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SortItemIDsInRowOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SortItemIDsInRowOrder.html"
source_sha256: 1ec1fa5f085276e5d520aa6a3a1fedea24165371a1a173d719cfcf481a23611a
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SortItemIDsInRowOrder

## Declaration

```csharp
protected IList<TIdentifier> SortItemIDsInRowOrder(IList<TIdentifier> ids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ids | TreeViewItem IDs. |

### Description

Returns a list sorted in the order in which they are shown in the TreeView.

This can be useful when drag-and-dropping a multiselection, and you need the order of the dropped items to be the same as they are in the TreeView. By default, dragged items are in the order the selection was made.
