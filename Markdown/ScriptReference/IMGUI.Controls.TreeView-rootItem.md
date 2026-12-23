---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView-rootItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView-rootItem.html"
source_sha256: c31eb9621946687eac08441493c2b47ee0c3191f1c103151576ffc3c826cfee8
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).rootItem

## Declaration

```csharp
Obsolete 

protected TreeViewItem rootItem;
```

### Description

The hidden root item of the TreeView (it is never rendered).

It has a depth of -1 whereas the rows of the TreeView will have a depth of 0 or higher. The rootItem can be used for traversing the items created in [BuildRoot](UIElements.TreeView.BuildRoot.md) (if a full tree was created).
