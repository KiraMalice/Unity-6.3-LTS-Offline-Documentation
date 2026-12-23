---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.FoldoutLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.DefaultGUI.FoldoutLabel.html"
source_sha256: bc8bb382c1d741cf475cd5075f78ddace96b59fc0d5eebb7ebd922503255247e
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.DefaultGUI.md).FoldoutLabel

## Declaration

```csharp
public static void FoldoutLabel(Rect rect,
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

Draws a foldout label that have correct text color when selected and/or focused.

This method uses the TreeView.DefaultStyles.foldoutLabel style that is different from the other label styles because it does not use left padding to ensure exact text placement after the foldout. This method uses the normal, focused, onNormal and onFocused GUIStyleStates of TreeView.DefaultStyles.foldoutLabel to ensure correct rendering of text above a selection colored background.
