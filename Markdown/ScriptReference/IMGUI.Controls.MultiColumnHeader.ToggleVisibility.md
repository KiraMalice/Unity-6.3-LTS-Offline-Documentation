---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.ToggleVisibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.ToggleVisibility.html"
source_sha256: 89f68734287f0230157307d765b2f7b0379b71532f0a566da332710682438872
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).ToggleVisibility

## Declaration

```csharp
protected void ToggleVisibility(int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| columnIndex | Toggle visibility for this column. |

### Description

Method for toggling the visibility of a column.

This is also called from the context menu of the MultiColumnHeader. This method toggles the visiblity state, calls ::ef::OnVisibleColumnsChanged which in turn dispatces the [visibleColumnsChanged](IMGUI.Controls.MultiColumnHeader-visibleColumnsChanged.md) event.
