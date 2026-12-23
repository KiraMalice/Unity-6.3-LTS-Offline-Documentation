---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.FocusControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.FocusControl.html"
source_sha256: f8f4704b2cc4e450f026749e1700448b4a7b5200b071306c61e2a5a1530db666
---

# [GUI](GUI.md).FocusControl

## Declaration

```csharp
public static void FocusControl(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name set using [SetNextControlName](GUI.SetNextControlName.md). |

### Description

Move keyboard focus to a named control.

Additional resources: [SetNextControlName](GUI.SetNextControlName.md), [GetNameOfFocusedControl](GUI.GetNameOfFocusedControl.md).  
  
For focusing text in Editor GUI text fields, see [EditorGUI.FocusTextInControl](EditorGUI.FocusTextInControl.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // When pressed the button, selects the "username" Textfield.
    public string username = "username";
    public string pwd = "a pwd";

    void OnGUI()
    {
        // Set the internal name of the textfield
        GUI.SetNextControlName("MyTextField");

        // Make the actual text field.
        username = GUI.TextField(new Rect(10, 10, 100, 20), username);
        pwd = GUI.TextField(new Rect(10, 40, 100, 20), pwd);

        // If the user presses this button, keyboard focus will move.
        if (GUI.Button(new Rect(10, 70, 80, 20), "Move Focus"))
            GUI.FocusControl("MyTextField");
    }
}
```
