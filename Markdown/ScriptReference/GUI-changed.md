---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI-changed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI-changed.html"
source_sha256: e87ed0d6f0705d4b9ece72cfb96cb6dff052f1ba39a49112e49bbb880fe58461
---

# [GUI](GUI.md).changed

## Declaration

```csharp
public static bool changed;
```

### Description

Returns true if any controls changed the value of the input data.

```csharp
// Draws a text field and when it gets modified prints a message
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string stringToEdit = "Modify me.";

    void OnGUI()
    {
        // Make a text field that modifies stringToEdit.
        stringToEdit = GUI.TextField(new Rect(10, 10, 200, 20), stringToEdit, 25);

        if (GUI.changed)
        {
            Debug.Log("Text field has changed.");
        }
    }
}
```
