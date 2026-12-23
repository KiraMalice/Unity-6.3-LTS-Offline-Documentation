---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.SetupParentsAndChildrenFromDepths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.SetupParentsAndChildrenFromDepths.html"
source_sha256: a35ede196ee61a0e6f78b99fc53083afdc9b3e5eb132f5cb2f792784fee6b1e7
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).SetupParentsAndChildrenFromDepths

## Declaration

```csharp
Obsolete 


protected static void SetupParentsAndChildrenFromDepths(TreeViewItem root,
IList<TreeViewItem> rows);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The hidden root item. |
| rows | TreeViewItems where only the depth property have been set. |

### Description

Utility method for initializing all the parent and children properties of the rows using the order and the depths values that have been set.

Some tree data models are based on order and depth information only. This method can be called after creating all the rows to initalize the ‘parent’ and ‘children’ properties for each TreeViewItem in ‘rows’ based on the depth information for each item. This method assumes that the data presented in `rows` is in the order it should appear from top to bottom in the TreeView.  
  
Additional resources: [SetupDepthsFromParentsAndChildren](UIElements.TreeView.SetupDepthsFromParentsAndChildren.md), [BuildRoot](UIElements.TreeView.BuildRoot.md).
