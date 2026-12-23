---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.SetupParentsAndChildrenFromDepths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.SetupParentsAndChildrenFromDepths.html"
source_sha256: 5473909cfd1c8ade18a28cd8f443b5c16f8130cbe164dfd7386c1072e41d6e46
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).SetupParentsAndChildrenFromDepths

## Declaration

```csharp
protected static void SetupParentsAndChildrenFromDepths(TreeViewItem<TIdentifier> root,
IList<TreeViewItem<TIdentifier>> rows);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The hidden root item. |
| rows | TreeViewItems where only the depth property have been set. |

### Description

Utility method for initializing all the parent and children properties of the rows using the order and the depths values that have been set.

Some tree data models are based on order and depth information only. This method can be called after creating all the rows to initalize the ‘parent’ and ‘children’ properties for each TreeViewItem in ‘rows’ based on the depth information for each item. This method assumes that the data presented in `rows` is in the order it should appear from top to bottom in the TreeView.  
  
Additional resources: [SetupDepthsFromParentsAndChildren](IMGUI.Controls.TreeView_1.SetupDepthsFromParentsAndChildren.md), [BuildRoot](IMGUI.Controls.TreeView_1.BuildRoot.md).
