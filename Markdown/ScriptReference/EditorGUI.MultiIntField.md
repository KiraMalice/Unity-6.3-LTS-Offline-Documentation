---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MultiIntField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MultiIntField.html"
source_sha256: abb0387927e9ce322c6304c562606ffe6c53cf8c038aaffe92e0e07a7e06fc23
---

# [EditorGUI](EditorGUI.md).MultiIntField

## Declaration

```csharp
public static void MultiIntField(Rect position,
GUIContent[] subLabels,
int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the integer field. |
| subLabels | Array with small labels to show in front of each int field. There is room for one letter per field only. |
| values | Array with the values to edit. |

### Description

Makes a multi-control with text fields for entering multiple integers in the same line.

The height of the multi-control depends on the total width of its editor window.
The control is drawn within the specified rectangle (position). If the control does not fit, it is drawn outside the rectangle.
Additional resources: [EditorGUIUtility.wideMode](EditorGUIUtility-wideMode.md).
