---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetRenameRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetRenameRect.html"
source_sha256: 4fded2048d851e29542985bb15f08deca37798e8d6a11a1c598b9ee8567e84df
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetRenameRect

## Declaration

```csharp
protected Rect GetRenameRect(Rect rowRect,
int row,
TreeViewItem<TIdentifier> item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rowRect | Row rect for the item currently being renamed. |
| row | Row index for the item currently being renamed. |
| item | TreeViewItem that are currently being renamed. |

### Returns

**Rect**
The rect where the rename overlay should appear.

### Description

Override this method if custom GUI handling are used in [RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md). This method for controls where the rename overlay appears.

By default the rename overlay matches the placement of the item's displayName text being rendered.
