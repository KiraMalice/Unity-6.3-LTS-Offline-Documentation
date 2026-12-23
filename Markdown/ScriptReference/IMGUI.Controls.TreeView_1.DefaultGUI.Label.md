---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.Label.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.Label.html"
source_sha256: 3485e7d0ee7cd384cc701d662cec638d9c7fa486046774d8702000ed5a30057e
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.DefaultGUI.md).Label

## Declaration

```csharp
public static void Label(Rect rect,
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

Draws a label that have correct text color when selected and/or focused.

This method uses the normal, focused, onNormal and onFocused GUIStyleStates of TreeView.DefaultStyles.label to ensure correct rendering of text above a selection background.
