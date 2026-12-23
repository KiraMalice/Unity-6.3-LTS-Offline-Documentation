---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISettings-doubleClickSelectsWord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISettings-doubleClickSelectsWord.html"
source_sha256: 3b64e0da5e70359ee88af1a482c57768c1d87a306abcbc9ce635c5e5eae2230c
---

# [GUISettings](GUISettings.md).doubleClickSelectsWord

## Declaration

```csharp
public bool doubleClickSelectsWord;
```

### Description

Should double-clicking select words in text fields.

By default is set to true.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    string str = "This is a string with \n two lines of text";

    void OnGUI()
    {
        GUI.skin.settings.doubleClickSelectsWord = false;
        str = GUILayout.TextArea(str);
    }
}
```
