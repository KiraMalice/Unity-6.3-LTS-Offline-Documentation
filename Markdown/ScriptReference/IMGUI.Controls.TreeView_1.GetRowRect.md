---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.GetRowRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.GetRowRect.html"
source_sha256: 70ecabd07cef4e5b12e18134b0b83c0b821cf9ab151b0373f493c971e2c71dcd
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).GetRowRect

## Declaration

```csharp
protected Rect GetRowRect(int row);
```

### Parameters

| Parameter | Description |
| --- | --- |
| row | Row index. |

### Returns

**Rect**
Row rect.

### Description

Get the rect for a row.

This rect is limited to the visible width of the scroll view. If the TreeView is using a [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) then the total width of all the columns can be found by MultiColumnHeaderState.widthOfAllVisibleColumns  
  
Additional resources: [GetRows](IMGUI.Controls.TreeView_1.GetRows.md).
