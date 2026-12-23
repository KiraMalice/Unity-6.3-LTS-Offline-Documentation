---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-fixedHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-fixedHeight.html"
source_sha256: 9f3d439dedfad36659b966ab6fda7f276d37063d10c4bf723956f6762a03fb7a
---

# [GUIStyle](GUIStyle.md).fixedHeight

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public float fixedHeight;
```

### Description

If non-0, any GUI elements rendered with this style will have the height specified here.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the value of fixedHeight.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.fixedHeight);
    }
}
```
