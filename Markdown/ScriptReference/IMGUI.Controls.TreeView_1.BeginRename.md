---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.BeginRename.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.BeginRename.html"
source_sha256: 65546e599c70fe5a0f7a6e94919aed00bdf6495cbc6c3ab557df85c0b7848b29
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).BeginRename

## Declaration

```csharp
public bool BeginRename(TreeViewItem<TIdentifier> item);
```

## Declaration

```csharp
public bool BeginRename(TreeViewItem<TIdentifier> item,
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

This renames the [TreeViewItem<T0>.displayName](IMGUI.Controls.TreeViewItem_1-displayName.md) string.
