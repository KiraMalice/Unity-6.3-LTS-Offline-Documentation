---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.LabelRightAligned.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.LabelRightAligned.html"
source_sha256: d42644dfc7112ce15e1b54308fea033f8e53bcd44cc7cfd50bcdb90507345225
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.DefaultGUI.md).LabelRightAligned

## Declaration

```csharp
public static void LabelRightAligned(Rect rect,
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

Draws a right aligned label that have correct text color when selected and/or focused.

This method uses the normal, focused, onNormal and onFocused GUIStyleStates of TreeView.DefaultStyles.label to ensure correct rendering of text above a selection background.
