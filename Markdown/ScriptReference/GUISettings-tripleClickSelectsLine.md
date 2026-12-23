---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISettings-tripleClickSelectsLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISettings-tripleClickSelectsLine.html"
source_sha256: b142355629fb123fee26a45f44d31d5840d6cf9b72c774b1b8662fc290d565e8
---

# [GUISettings](GUISettings.md).tripleClickSelectsLine

## Declaration

```csharp
public bool tripleClickSelectsLine;
```

### Description

Should triple-clicking select whole text in text fields.

Bu default is set to true.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Disables line selecting with triple click on the text area
    string str = "This is a string with \n two lines of text";

    void OnGUI()
    {
        GUI.skin.settings.tripleClickSelectsLine = false;
        str = GUILayout.TextArea(str);
    }
}
```
