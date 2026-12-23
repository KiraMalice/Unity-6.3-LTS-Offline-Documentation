---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.OnGUI.html"
source_sha256: 9264caafb4cf1b14bda7799cbd09f63c7005de445f0132ce3c56b30b9f6ee2dc
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).OnGUI

## Declaration

```csharp
public void OnGUI(Rect rect,
float xScroll);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xScroll | Horizontal scroll offset. |
| rect | Rect where the MultiColumnHeader is drawn in. |

### Description

Render and handle input for the MultiColumnHeader at the given rect.

If the given `xScroll` is not 0 then the column headers will be scrolled but still clipped to the given Rect. This method can be overriden for complete custom behavior and rendering. For custom handling of indivdual column headers then see [ColumnHeaderGUI](IMGUI.Controls.MultiColumnHeader.ColumnHeaderGUI.md).
