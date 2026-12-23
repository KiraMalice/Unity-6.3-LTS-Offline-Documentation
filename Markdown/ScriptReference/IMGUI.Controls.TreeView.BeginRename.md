---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.BeginRename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.BeginRename.html"
source_sha256: 4e6ca470e5945c9b80fe501f58483d73275d1e3e39baac30de183666b39e6627
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).BeginRename

## Declaration

```csharp
Obsolete 


public bool BeginRename(TreeViewItem item);
```

## Declaration

```csharp
Obsolete 


public bool BeginRename(TreeViewItem item,
float delay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Item to rename. |
| delay | Delay in seconds until the rename overlay shows. |

### Returns

**bool**
Returns true if renaming was started. Returns false if renaming was already active.

### Description

Shows the rename overlay for a TreeViewItem.

This renames the TreeViewItem.displayName string.
