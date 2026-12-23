---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1-cellMargin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1-cellMargin.html"
source_sha256: 6f4d679355b26558c11627a06155e4bdf221cab3196d212ae5d16e8b1f009f18
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).cellMargin

## Declaration

```csharp
protected float cellMargin;
```

### Description

When using a MultiColumnHeader this value adjusts the cell rects provided for all columns except the tree foldout column.

This value is used for all cell margins except the column with the tree view foldouts since that column uses [baseIndent](IMGUI.Controls.TreeView_1-baseIndent.md) and assumes full width for rename overlay placement.  
  
Additional resources: [IMGUI.Controls.TreeView\_1.RowGUIArgs.IMGUI.Controls.TreeView\_1.RowGUIArgs](IMGUI.Controls.TreeView_1.RowGUIArgs.GetCellRect.md).
