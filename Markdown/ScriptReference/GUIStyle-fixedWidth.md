---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-fixedWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-fixedWidth.html"
source_sha256: 5c79fe5d5957842b742536326ac1fe73c23b9aa82b04ae1422213593a2cb6e6b
---

# [GUIStyle](GUIStyle.md).fixedWidth

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public float fixedWidth;
```

### Description

If non-0, any GUI elements rendered with this style will have the width specified here.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the value of fixedWidth.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.fixedWidth);
    }
}
```
