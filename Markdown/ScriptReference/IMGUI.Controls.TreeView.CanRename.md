---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.CanRename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.CanRename.html"
source_sha256: e6aad90c437dd13f18d86463ce4728f9f95733c473c9596d2ec11345266f2e0f
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).CanRename

## Declaration

```csharp
Obsolete 


protected bool CanRename(TreeViewItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Can this item be renamed? |

### Description

Override this method to control whether the item can be renamed using a keyboard shortcut or when clicking an already selected item.

Keyboard shortcuts: Windows/Linux: F2; Mac OS X: Return.
Default behavior: returns false.
