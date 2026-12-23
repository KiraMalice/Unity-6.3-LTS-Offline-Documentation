---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.CanBeParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.CanBeParent.html"
source_sha256: 61a71f802ae64b0f0ab3df51ab5389c5792772b020030019319d08121e46e47d
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).CanBeParent

## Declaration

```csharp
Obsolete 


protected bool CanBeParent(TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be a parent? |

### Description

Override this method to control which items are allowed to be parents.

This is called internally by the TreeView to determine dragging behavior. For list views this function should just return false to prevent any reparenting.  
Default behavior: returns true.
