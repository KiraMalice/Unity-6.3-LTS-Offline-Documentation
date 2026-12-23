---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.GetRenameRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.GetRenameRect.html"
source_sha256: b1c3880fde15bc824eddb51ae9cada316b8175a04c5d84675908b99a421c649c
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).GetRenameRect

## Declaration

```csharp
Obsolete 


protected Rect GetRenameRect(Rect rowRect,
int row,
TreeViewItem item);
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

Override this method if custom GUI handling are used in [RowGUI](UIElements.TreeView.RowGUI.md). This method for controls where the rename overlay appears.

By default the rename overlay matches the placement of the item's displayName text being rendered.
