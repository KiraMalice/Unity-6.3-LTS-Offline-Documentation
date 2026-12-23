---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetCellRectForTreeFoldouts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetCellRectForTreeFoldouts.html"
source_sha256: c51e067713de9adfadb9ca0ee074fe7b361837a97f18b31cfe67e5ca4cb71ef7
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetCellRectForTreeFoldouts

## Declaration

```csharp
protected Rect GetCellRectForTreeFoldouts(Rect rowRect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rowRect | Rect for a row. |

### Returns

**Rect**
Cell rect in a multi column setup.

### Description

Utility for multi column setups. This method will clip the input rowRect against the column rect defined by columnIndexForTreeFoldouts to get the cell rect where the the foldout arrows appear.

Additional resources: [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).
