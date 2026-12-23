---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin.FindStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin.FindStyle.html"
source_sha256: 85e777739582688217b198091e1f7c8539ec06470b40145062e68047ef675434
---

# [GUISkin](GUISkin.md).FindStyle

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle FindStyle(string styleName);
```

### Description

Try to search for a [GUIStyle](GUIStyle.md). This functions returns NULL and does not give an error.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Checks if a style name exists

    string aStyleName = "A Style I have";

    void OnGUI()
    {
        if (GUI.skin.FindStyle(aStyleName) == null)
        {
            Debug.LogWarning("No style named \"" + aStyleName + "\" could be found");
        }
    }
}
```
