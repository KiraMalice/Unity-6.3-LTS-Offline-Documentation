---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.SortingButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.SortingButton.html"
source_sha256: 6f226af620df394c9906af984726ef13739cfe9aee292f7c09076b1a714f7caf
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).SortingButton

## Declaration

```csharp
protected void SortingButton(IMGUI.Controls.MultiColumnHeaderState.Column column,
Rect headerRect,
int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| column | Column data. |
| headerRect | Column header rect. |
| columnIndex | Column index. |

### Description

Provides the button logic for a column header and the rendering of the sorting arrow (if visible).

Can be used if overriding [ColumnHeaderGUI](IMGUI.Controls.MultiColumnHeader.ColumnHeaderGUI.md) to provide the default behavior when clicking a column header.
