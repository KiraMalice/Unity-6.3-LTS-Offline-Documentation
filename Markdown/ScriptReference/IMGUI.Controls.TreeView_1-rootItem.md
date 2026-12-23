---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1-rootItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1-rootItem.html"
source_sha256: c35f2b23d4bf43cddd999e4cb6a51a6ee4de2545f2bba7c25ab16cba2efe42c2
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).rootItem

## Declaration

```csharp
protected TreeViewItem<TIdentifier> rootItem;
```

### Description

The hidden root item of the TreeView (it is never rendered).

It has a depth of -1 whereas the rows of the TreeView will have a depth of 0 or higher. The rootItem can be used for traversing the items created in [BuildRoot](IMGUI.Controls.TreeView_1.BuildRoot.md) (if a full tree was created).
