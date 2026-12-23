---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.BeginChangeCheck.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.BeginChangeCheck.html"
source_sha256: e5735fdc5e3b54109b365aebc307d189bf2ec182ead206db27acae0bb2a2ddad
---

# [EditorGUI](EditorGUI.md).BeginChangeCheck

## Declaration

```csharp
public static void BeginChangeCheck();
```

### Description

Starts a new code block to check for GUI changes.

Use this in combination with [EditorGUI.EndChangeCheck](EditorGUI.EndChangeCheck.md) to create a code block that checks if the GUI state changed for just the controls contained in that block.  
This method is different from [GUI.changed](GUI-changed.md), which returns true for *any* changes to the GUI state. BeginChangeCheck() limits the check to a specific set of controls.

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

        // End the code block and update the label if a change occurs.
        // Note: This indicates user interaction with the slider but does not guarantee that a SerializedProperty has changed.
        // To have the updated value, call serializedObject.ApplyModifiedProperties().
        if (EditorGUI.EndChangeCheck())
        {
            labelText = sliderValue.ToString();
        }
    }
}
```
