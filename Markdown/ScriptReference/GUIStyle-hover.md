---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-hover.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-hover.html"
source_sha256: ddcbebd05aa2d56118814760696e6b0f0e48e2430e09cb5763ba459a9d8c0f56
---

# [GUIStyle](GUIStyle.md).hover

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState hover;
```

### Description

Rendering settings for when the mouse is hovering over the control.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the text color that button is using
    // when the mouse is hovering over a control

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.hover.textColor);
    }
}
```
