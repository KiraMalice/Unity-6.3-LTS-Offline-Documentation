---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-alignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-alignment.html"
source_sha256: cbb84763affa71919faedb773824a2eacdafa9300172f65f8ae81727fad4a7f9
---

# [GUIStyle](GUIStyle.md).alignment

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public TextAnchor alignment;
```

### Description

Text alignment.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints how text alignment is set.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.alignment);
    }
}
```
