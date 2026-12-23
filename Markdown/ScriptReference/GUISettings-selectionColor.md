---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISettings-selectionColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISettings-selectionColor.html"
source_sha256: 1411e747a80bf71f615676420275e62e31e5d2801e404c3483023943ffedfd6d
---

# [GUISettings](GUISettings.md).selectionColor

## Declaration

```csharp
public Color selectionColor;
```

### Description

The color of the selection rect in text fields.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    string str = "This is a string with \n two lines of text";

    void OnGUI()
    {
        GUI.skin.settings.selectionColor = Color.cyan;
        str = GUILayout.TextArea(str);
    }
}
```
