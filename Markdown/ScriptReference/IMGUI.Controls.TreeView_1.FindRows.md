---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.FindRows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.FindRows.html"
source_sha256: 903e482401e1d5564f2bc7850f65f9694c342e2c4dfe66c01f45b0711529f052
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).FindRows

## Declaration

```csharp
protected IList<TreeViewItem<TIdentifier>> FindRows(IList<TIdentifier> ids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ids | TreeViewItem IDs. |

### Returns

**IList<TreeViewItem<TIdentifier>>**
TreeViewItems.

### Description

Useful for converting from TreeViewItem IDs to TreeViewItems using the current rows.
