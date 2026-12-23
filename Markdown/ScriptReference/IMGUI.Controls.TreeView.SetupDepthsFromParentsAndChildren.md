---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.SetupDepthsFromParentsAndChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.SetupDepthsFromParentsAndChildren.html"
source_sha256: 79a02a991189371d39c52e753d83c0b79846064ec2fc576a2ca7e3a2accdd280
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).SetupDepthsFromParentsAndChildren

## Declaration

```csharp
Obsolete 


protected static void SetupDepthsFromParentsAndChildren(TreeViewItem root);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | TreeViewItem from which the descendentans should have their depth updated. |

### Description

Utility method using the depth of the input TreeViewItem to set the correct depths for all its descendant TreeViewItems.

This method can be used to intitialize the TreeViewItems depth values after setting up the children properties of the TreeViewItems.  
  
Additional resources: [SetupDepthsFromParentsAndChildren](UIElements.TreeView.SetupDepthsFromParentsAndChildren.md), [BuildRoot](UIElements.TreeView.BuildRoot.md).
