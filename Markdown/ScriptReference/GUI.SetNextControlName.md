---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.SetNextControlName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.SetNextControlName.html"
source_sha256: b8fdcb5521b32051139913bc4b542b56b4242afce0adf61724d516c1cdea7442
---

# [GUI](GUI.md).SetNextControlName

## Declaration

```csharp
public static void SetNextControlName(string name);
```

### Description

Set the name of the next control.

This makes the following control be registered with a given name.  
  
Additional resources: [GetNameOfFocusedControl](GUI.GetNameOfFocusedControl.md), [FocusControl](GUI.FocusControl.md).

```csharp
// Sets the login textfield with "user".  If it is selected and the user
// presses enter, it prints Login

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
        if (Event.current.Equals(Event.KeyboardEvent("return")) && GUI.GetNameOfFocusedControl() == "user")
            Debug.Log("Login");

        if (GUI.Button(new Rect(150, 10, 50, 20), "Login"))
            Debug.Log("Login");
    }
}
```
