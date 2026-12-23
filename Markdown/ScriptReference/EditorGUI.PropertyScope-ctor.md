---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.PropertyScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.PropertyScope-ctor.html"
source_sha256: 31df3fa8a6e5bb25536e46f32a10c01df9b57b033acff67fdd19bacb6e179e8c
---

# EditorGUI.PropertyScope Constructor

## Declaration

```csharp
public EditorGUI.PropertyScope(Rect totalPosition,
GUIContent label,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| totalPosition | Rectangle on the screen to use for the control, including label if applicable. |
| label | Label in front of the slider. Use null to use the name from the SerializedProperty. Use GUIContent.none to not display a label. |
| property | The SerializedProperty to use for the control. |

### Description

Create a new PropertyScope and begin the corresponding property.
