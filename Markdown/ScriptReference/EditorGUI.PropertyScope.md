---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.PropertyScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.PropertyScope.html"
source_sha256: 20adbcc23bf49cac3e5a371d25907b5cbdca01164fa859d265cc8a72b365d90e
---

# PropertyScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Create a Property wrapper, useful for making regular GUI controls work with [SerializedProperty](SerializedProperty.md).

Most [EditorGUI](EditorGUI.md) and [EditorGUILayout](EditorGUILayout.md) GUI controls already have overloads that work with SerializedProperty.
However, for GUI controls that don't handle SerializedProperty you can wrap them inside BeginProperty and EndProperty as shown in the example below.
You can use this for your own custom GUI controls too.  
  
BeginProperty and EndProperty automatically handle default labels, bold font for Prefab overrides, revert to Prefab right click menu, and setting [showMixedValue](EditorGUI-showMixedValue.md) to true if the values of the property are different when multi-object editing.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleClass : MonoBehaviour
{
    // A slider function that takes a SerializedProperty
    void Slider(Rect position, SerializedProperty prop, float leftValue, float rightValue, GUIContent label)
    {
        using (var scope = new EditorGUI.PropertyScope(position, label, prop))
        {
            label = scope.content;
            EditorGUI.BeginChangeCheck();
            var newValue = EditorGUI.Slider(position, label, prop.floatValue, leftValue, rightValue);
            // Only assign the value back if it was actually changed by the user.
            // Otherwise a single value will be assigned to all objects when multi-object editing,
            // even when the user didn't touch the control.
            if (EditorGUI.EndChangeCheck())
                prop.floatValue = newValue;
        }
    }
}
```

Additional resources: [BeginProperty](EditorGUI.BeginProperty.md).

### Properties

| Property | Description |
| --- | --- |
| [content](EditorGUI.PropertyScope-content.md) | The actual label to use for the control. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.PropertyScope](EditorGUI.PropertyScope-ctor.md) | Create a new PropertyScope and begin the corresponding property. |
