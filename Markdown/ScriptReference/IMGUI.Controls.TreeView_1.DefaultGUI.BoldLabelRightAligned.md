---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.BoldLabelRightAligned.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.BoldLabelRightAligned.html"
source_sha256: 318b88d198706f0f92c0586832339150d4bf0f1eeb84e7dc14c35fb84df5e449
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.DefaultGUI.md).BoldLabelRightAligned

## Declaration

```csharp
public static void BoldLabelRightAligned(Rect rect,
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

Draws a bold right aligned label that have correct text color when selected and/or focused.

This method uses the normal, focused, onNormal and onFocused GUIStyleStates of TreeView.DefaultStyles.boldRightAlignedLabel to ensure correct rendering of text above a selection background.
