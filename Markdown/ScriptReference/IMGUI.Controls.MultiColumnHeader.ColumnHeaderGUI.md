---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.ColumnHeaderGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.ColumnHeaderGUI.html"
source_sha256: cb5e960e1ba208c18edb2a395e6074a7504f74995fa33961c3bed2c1955adbf4
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).ColumnHeaderGUI

## Declaration

```csharp
protected void ColumnHeaderGUI(IMGUI.Controls.MultiColumnHeaderState.Column column,
Rect headerRect,
int columnIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| column | Column header data. |
| headerRect | Rect for column header. |
| columnIndex | Column index. |

### Description

Override to customize the GUI of a single column header.

This method is called for each column in the MultiColumnHeader. Call base.ColumnHeaderGUI to ensure default GUI handling.
