---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CanRename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CanRename.html"
source_sha256: 5cf18e3e67019aab2d871a76756f643bffdbed057f6d421b3c0e26e81b48c95d
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CanRename

## Declaration

```csharp
protected bool CanRename(TreeViewItem<TIdentifier> item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be renamed? |

### Description

Override this method to control whether the item can be renamed using a keyboard shortcut or when clicking an already selected item.

Keyboard shortcuts: Windows/Linux: F2; Mac OS X: Return.
Default behavior: returns false.
