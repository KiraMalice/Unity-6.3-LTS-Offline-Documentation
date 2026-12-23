---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MultiFloatField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MultiFloatField.html"
source_sha256: 6b195fb1152cc08ed10736dfeec30ea228fb6732254179b68d2f96af6ab03163
---

# [EditorGUI](EditorGUI.md).MultiFloatField

## Declaration

```csharp
public static void MultiFloatField(Rect position,
GUIContent[] subLabels,
float[] values);
```

## Declaration

```csharp
public static void MultiFloatField(Rect position,
GUIContent label,
GUIContent[] subLabels,
float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the float field. |
| label | Optional label to display in front of the float field. |
| subLabels | Array with small labels to show in front of each float field. There is room for one letter per field only. |
| values | Array with the values to edit. |

### Description

Makes a multi-control with text fields for entering multiple floats in the same line.

The height of the multi-control depends on the total width of its editor window.
The control is drawn within the specified rectangle (position). If the control does not fit, it is drawn outside the rectangle.
Additional resources: [EditorGUIUtility.wideMode](EditorGUIUtility-wideMode.md).
