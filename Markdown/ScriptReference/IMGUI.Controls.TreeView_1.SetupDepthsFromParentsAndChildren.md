---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetupDepthsFromParentsAndChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetupDepthsFromParentsAndChildren.html"
source_sha256: 2346fb881dd7c77c98a7882549a7dfeed5e5ccae18e1915c3d06894d456e7908
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetupDepthsFromParentsAndChildren

## Declaration

```csharp
protected static void SetupDepthsFromParentsAndChildren(TreeViewItem<TIdentifier> root);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | TreeViewItem from which the descendentans should have their depth updated. |

### Description

Utility method using the depth of the input TreeViewItem to set the correct depths for all its descendant TreeViewItems.

This method can be used to intitialize the TreeViewItems depth values after setting up the children properties of the TreeViewItems.  
  
Additional resources: [SetupDepthsFromParentsAndChildren](IMGUI.Controls.TreeView_1.SetupDepthsFromParentsAndChildren.md), [BuildRoot](IMGUI.Controls.TreeView_1.BuildRoot.md).
