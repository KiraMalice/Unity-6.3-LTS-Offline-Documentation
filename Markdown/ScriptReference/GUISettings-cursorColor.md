---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISettings-cursorColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISettings-cursorColor.html"
source_sha256: bc952e3a6d478dc572e1dfbb78ec8c44df9a7c16afc38b9665be889679a4a15c
---

# [GUISettings](GUISettings.md).cursorColor

## Declaration

```csharp
public Color cursorColor;
```

### Description

The color of the cursor in text fields.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Set the cursor color to Cyan.
    string str = "This is a string with \n two lines of text";

    void OnGUI()
    {
        GUI.skin.settings.cursorColor = Color.cyan;
        str = GUILayout.TextArea(str);
    }
}
```
