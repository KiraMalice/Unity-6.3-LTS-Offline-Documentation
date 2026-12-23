---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.ShowAsDropDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.ShowAsDropDown.html"
source_sha256: 33f6a5da312d25ab2461ad04da515a23c1576c0c68539dbb906e0e1179d5b854
---

# [EditorWindow](EditorWindow.md).ShowAsDropDown

## Declaration

```csharp
public void ShowAsDropDown(Rect buttonRect,
Vector2 windowSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buttonRect | The button from which the position of the window will be determined (see description). |
| windowSize | The initial size of the window. |

### Description

Shows a window with dropdown behaviour and styling.

The window is styled in the same way as a [PopupWindow](PopupWindow.md). The window is automatically closed when it loses focus.
Note this function auto-fits the window to screen while trying to place it first below then above the button it was triggered from.
This means the windowSize might change when fitting it to screen, so you should make sure you read the 'position' afterwards
to check whether the size was cropped.
