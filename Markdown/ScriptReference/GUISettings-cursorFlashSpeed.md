---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISettings-cursorFlashSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISettings-cursorFlashSpeed.html"
source_sha256: 5704fba6c2b83847c43eb3a5ce13daefb220757f9ffc040127bb9afac7b34df2
---

# [GUISettings](GUISettings.md).cursorFlashSpeed

## Declaration

```csharp
public float cursorFlashSpeed;
```

### Description

The speed of text field cursor flashes.

This is how many flashes / second. If you set it to 0, flashing will be disabled. If you set it to -1, the flashing speed will match the system default of the end user.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    string str = "This is a string with \n two lines of text";

    void OnGUI()
    {
        GUI.skin.settings.cursorFlashSpeed = 3;
        str = GUILayout.TextArea(str);
    }
}
```
