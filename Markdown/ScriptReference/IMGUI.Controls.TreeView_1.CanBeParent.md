---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CanBeParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CanBeParent.html"
source_sha256: 5e7fbbb4cdae4feff63c35586f096106a138b36b61ea9bd9249562dd7156b0c1
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CanBeParent

## Declaration

```csharp
protected bool CanBeParent(TreeViewItem<TIdentifier> item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be a parent? |

### Description

Override this method to control which items are allowed to be parents.

This is called internally by the TreeView to determine dragging behavior. For list views this function should just return false to prevent any reparenting.  
Default behavior: returns true.
