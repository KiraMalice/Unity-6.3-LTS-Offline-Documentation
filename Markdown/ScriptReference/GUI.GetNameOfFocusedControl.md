---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.GetNameOfFocusedControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.GetNameOfFocusedControl.html"
source_sha256: a42ab456d9b0665e9fc7eaffa83e5c0ff2c1e3764702ccf1123cfb05785ee9e1
---

# [GUI](GUI.md).GetNameOfFocusedControl

## Declaration

```csharp
public static string GetNameOfFocusedControl();
```

### Description

Get the name of named control that has focus.

Control names are set up by using [SetNextControlName](GUI.SetNextControlName.md). When a named control has focus, this function will return its name. If no control has focus or the focused control has no name set, an empty string will be returned instead.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string login = "username";
    public string login2 = "no action here";

    void OnGUI()
    {
        GUI.SetNextControlName("user");
        login = GUI.TextField(new Rect(10, 10, 130, 20), login);

        login2 = GUI.TextField(new Rect(10, 40, 130, 20), login2);
        if (Event.current.isKey && Event.current.keyCode == KeyCode.Return && GUI.GetNameOfFocusedControl() == "user")
            Debug.Log("Login");

        if (GUI.Button(new Rect(150, 10, 50, 20), "Login"))
            Debug.Log("Login");
    }
}
```

Additional resources: [SetNextControlName](GUI.SetNextControlName.md), [FocusControl](GUI.FocusControl.md).
