---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.EndChangeCheck.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.EndChangeCheck.html"
source_sha256: 51f8e3a2fdf187132a090131b9964fe164136ca8d09e610eceae9492aa48e4df
---

# [EditorGUI](EditorGUI.md).EndChangeCheck

## Declaration

```csharp
public static bool EndChangeCheck();
```

### Returns

**bool**
Returns true if GUI state changed since the call to [EditorGUI.BeginChangeCheck](EditorGUI.BeginChangeCheck.md), otherwise false.

### Description

Ends a code block and checks for any GUI changes.

Use this in combination with [EditorGUI.BeginChangeCheck](EditorGUI.BeginChangeCheck.md) to create a code block that checks if the GUI state changed for just the controls contained in the block.  
That is, unlike [GUI.changed](GUI-changed.md) which returns true for *any* changes to the GUI state, this allows limiting the check to a specific set of controls.

```csharp
using UnityEditor;

public class ExampleWindow : EditorWindow
{
    float sliderValue = 0;
    string labelText = "-";

    [MenuItem("Window/Example Window")]
    static void Init()
    {
        var example = (ExampleWindow)EditorWindow.GetWindow(typeof(ExampleWindow));
        example.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.LabelField("New value", labelText);

        // Start a code block to check for GUI changes
        EditorGUI.BeginChangeCheck();

        sliderValue = EditorGUILayout.Slider(sliderValue, 0, 1);

        // End the code block and update the label if a change occurred
        // Note: This indicates user interaction with the slider but does not guarantee that a SerializedProperty has changed.
        // To have the updated value, call serializedObject.ApplyModifiedProperties().
        if (EditorGUI.EndChangeCheck())
        {
            labelText = sliderValue.ToString();
        }
    }
}
```
