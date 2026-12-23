---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs-rowRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.RowGUIArgs-rowRect.html"
source_sha256: ed1865c205891adfb8e62b56071826a1edfb591a28becbb788ae3c531dc2f067
---

**Method group is Obsolete**

# [TreeView.RowGUIArgs](IMGUI.Controls.TreeView.RowGUIArgs.md).rowRect

## Declaration

```csharp
Obsolete 

public Rect rowRect;
```

### Description

Row rect for the current row being handled.

This rect is limited to the visible width of the scroll view. If the TreeView is using a [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) then the total width of all the columns can be found by [MultiColumnHeaderState.widthOfAllVisibleColumns](IMGUI.Controls.MultiColumnHeaderState-widthOfAllVisibleColumns.md).  
  
Additional resources: GetRowRect.
