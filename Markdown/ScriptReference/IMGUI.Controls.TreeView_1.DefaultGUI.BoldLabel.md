---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.BoldLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.BoldLabel.html"
source_sha256: d4d80a578584461e0f4e866957cc3e858d236c8ac6a0a329281ff00a5f50ae6c
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.DefaultGUI.md).BoldLabel

## Declaration

```csharp
public static void BoldLabel(Rect rect,
string label,
bool selected,
bool focused);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rect to render the text in. |
| label | Label to render. |
| selected | Selected state used for determining text color. |
| focused | Focused state used for determining text color. |

### Description

Draws a bold label that have correct text color when selected and/or focused.

This method uses the normal, focused, onNormal and onFocused GUIStyleStates of TreeView.DefaultStyles.boldLabel to ensure correct rendering of text above a selection background.
