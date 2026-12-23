---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-fieldWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-fieldWidth.html"
source_sha256: ae5deeebb72e5af8a4b5272c13455db111f43bbfd1577984d4ec633c5ef61ab7
---

# [EditorGUIUtility](EditorGUIUtility.md).fieldWidth

## Declaration

```csharp
public static float fieldWidth;
```

### Description

The minimum width in pixels reserved for the fields of Editor GUI controls.

Most Editor GUI controls consist of a label as well as the control field itself. The minimum width of the field is controlled by the fieldWidth value. Fields often appear wider than the minimum width, since Editor GUI controls are usually set to occupy a [Rect](Rect.md) that expands to fill the available horizontal space. Within this Rect, the field will take up all the space not used by the [EditorGUIUtility.labelWidth](EditorGUIUtility-labelWidth.md).  
  
The fieldWidth also controls the width of the text field in [EditorGUI.Slider](EditorGUI.Slider.md) controls.
