---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.FocusTextInControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.FocusTextInControl.html"
source_sha256: 1f019b925f2a23354671c84d47888b708ab889df2fc61e86cb475f8b22226cb2
---

# [EditorGUI](EditorGUI.md).FocusTextInControl

## Declaration

```csharp
public static void FocusTextInControl(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name set using [GUI.SetNextControlName](GUI.SetNextControlName.md). |

### Description

Move keyboard focus to a named text field and begin editing of the content.

In Editor GUI, text fields can have keyboard focus without the text being edited. For example you may switch focus between text fields or other controls by using the up and down arrow keys. Once you click inside the text field, editing of the text itself begins and the arrow keys are then used to navigate the text content. [EditorGUI.FocusTextInControl](EditorGUI.FocusTextInControl.md) is like [GUI.FocusControl](GUI.FocusControl.md) in that it gives keyboard focus to a control, but it also begins editing of the text itself.  
  
Additional resources: [GUI.SetNextControlName](GUI.SetNextControlName.md), [GUI.GetNameOfFocusedControl](GUI.GetNameOfFocusedControl.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : EditorWindow
{
    // When pressed the button, selects the "username" Textfield.
    string username = "username";
    string pwd = "a pwd";
    void OnInspectorGUI()
    {
        // Set the internal name of the textfield
        GUI.SetNextControlName("MyTextField");

        // Make the actual text field.
        username = EditorGUI.TextField(new Rect(10, 10, 100, 20), username);
        pwd = EditorGUI.TextField(new Rect(10, 40, 100, 20), pwd);

        // If the user presses this button, keyboard focus will move.
        if (GUI.Button(new Rect(10, 70, 80, 20), "Move Focus"))
        {
            EditorGUI.FocusTextInControl("MyTextField");
        }
    }
}
```
