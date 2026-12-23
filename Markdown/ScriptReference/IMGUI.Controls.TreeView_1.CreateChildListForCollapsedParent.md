---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CreateChildListForCollapsedParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CreateChildListForCollapsedParent.html"
source_sha256: fcf99031f30ffe29135c49ea705298c1b6cf2ca9277fcffc47d9fabce1ea2cd8
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CreateChildListForCollapsedParent

## Declaration

```csharp
protected static List<TreeViewItem<TIdentifier>> CreateChildListForCollapsedParent();
```

### Description

Creates a dummy TreeViewItem list. Useful when overriding [BuildRows](IMGUI.Controls.TreeView_1.BuildRows.md) to prevent building a full tree of items.

When building the rows in BuildRows, it is not necessary to create items for descendants of collapsed items because these descendants are not visible. This can be a useful optimization, particularly in large trees or trees that change often. However, collapsed items still require a foldout arrow to be shown to indicate the presence of children. This is achieved by creating a dummy list and assigning it to the TreeViewItem.children property of the collapsed parent TreeViewItem.  
  
Additional resources: [BuildRows](IMGUI.Controls.TreeView_1.BuildRows.md). [IsChildListForACollapsedParent](IMGUI.Controls.TreeView_1.IsChildListForACollapsedParent.md).
