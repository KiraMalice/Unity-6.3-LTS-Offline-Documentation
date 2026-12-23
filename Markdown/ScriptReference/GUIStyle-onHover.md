---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-onHover.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-onHover.html"
source_sha256: ad39415f6ed455551a9f5df4ff0f436be59d0c327f650abbce0c6af84acecd03
---

# [GUIStyle](GUIStyle.md).onHover

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState onHover;
```

### Description

Rendering settings for when the control is turned on and the mouse is hovering it.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.onHover.textColor = Color.cyan;
    }
}
```
