---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.CreateChildListForCollapsedParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.CreateChildListForCollapsedParent.html"
source_sha256: 21e8ad3bf4e36cb239532972f8a2bc3f416e1a5cd3af4e1df19485af76427523
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).CreateChildListForCollapsedParent

## Declaration

```csharp
Obsolete 


protected static List<TreeViewItem> CreateChildListForCollapsedParent();
```

### Description

Creates a dummy TreeViewItem list. Useful when overriding [BuildRows](UIElements.TreeView.BuildRows.md) to prevent building a full tree of items.

When building the rows in BuildRows, it is not necessary to create items for descendants of collapsed items because these descendants are not visible. This can be a useful optimization, particularly in large trees or trees that change often. However, collapsed items still require a foldout arrow to be shown to indicate the presence of children. This is achieved by creating a dummy list and assigning it to the TreeViewItem.children property of the collapsed parent TreeViewItem.  
  
Additional resources: [BuildRows](UIElements.TreeView.BuildRows.md). [IsChildListForACollapsedParent](UIElements.TreeView.IsChildListForACollapsedParent.md).
