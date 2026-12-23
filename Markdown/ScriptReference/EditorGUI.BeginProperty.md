---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.BeginProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.BeginProperty.html"
source_sha256: 813089de930c447083997b99e3aee24a00086888513c08ab84973cda4ac98e75
---

# [EditorGUI](EditorGUI.md).BeginProperty

## Declaration

```csharp
public static GUIContent BeginProperty(Rect totalPosition,
GUIContent label,
SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| totalPosition | Rectangle on the screen to use for the control, including label if applicable. |
| label | Optional label in front of the slider. Use null to use the name from the SerializedProperty. Use GUIContent.none to not display a label. |
| property | The SerializedProperty to use for the control. |

### Returns

**GUIContent**
The actual label to use for the control.

### Description

Create a Property wrapper, useful for making regular GUI controls work with [SerializedProperty](SerializedProperty.md).

Most [EditorGUI](EditorGUI.md) and [EditorGUILayout](EditorGUILayout.md) GUI controls already have overloads that work with SerializedProperty.
However, for GUI controls that don't handle SerializedProperty you can wrap them inside BeginProperty and EndProperty as shown in the example below.
You can use this for your own custom GUI controls too.  
  
BeginProperty and EndProperty automatically handle default labels, bold font for Prefab overrides, revert to Prefab right click menu, and setting [showMixedValue](EditorGUI-showMixedValue.md) to true if the values of the property are different when multi-object editing.

```csharp
using UnityEngine;
using UnityEditor;


class Example : MonoBehaviour
{
    // A slider function that takes a SerializedProperty
    void Slider(Rect position, SerializedProperty property, float leftValue, float rightValue, GUIContent label)
    {
        label = EditorGUI.BeginProperty(position, label, property);

        EditorGUI.BeginChangeCheck();
        var newValue = EditorGUI.Slider(position, label, property.floatValue, leftValue, rightValue);
        // Only assign the value back if it was actually changed by the user.
        // Otherwise a single value will be assigned to all objects when multi-object editing,
        // even when the user didn't touch the control.
        if (EditorGUI.EndChangeCheck())
        {
            property.floatValue = newValue;
        }
        EditorGUI.EndProperty();
    }
}
```

Additional resources: [EndProperty](EditorGUI.EndProperty.md).
