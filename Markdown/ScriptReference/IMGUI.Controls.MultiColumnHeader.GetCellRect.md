---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.GetCellRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.GetCellRect.html"
source_sha256: d01eea316f94ebe271e68b405b9d9ee250f68107895ecaaf63c23ebbd7b3e942
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).GetCellRect

## Declaration

```csharp
public Rect GetCellRect(int visibleColumnIndex,
Rect rowRect);
```

### Description

Calculates a cell rect for a column and row using the visibleColumnIndex and rowRect parameters.

Note that columns can be hidden so to get the visible column index from a column index use the method: [GetVisibleColumnIndex](IMGUI.Controls.MultiColumnHeader.GetVisibleColumnIndex.md).
