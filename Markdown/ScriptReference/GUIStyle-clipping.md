---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-clipping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-clipping.html"
source_sha256: b2cd1988b3c1425292d462b4a7a63f79056ff16c3e66a4aa1ad5b15443c9850b
---

# [GUIStyle](GUIStyle.md).clipping

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public TextClipping clipping;
```

### Description

What to do when the contents to be rendered is too large to fit within the area given.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints how is managed the text when the contents rendered
    // are too large to fir in the area given.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.clipping);
    }
}
```
