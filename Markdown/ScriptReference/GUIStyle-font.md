---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-font.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-font.html"
source_sha256: 5f953627a55967fd37263c4eb44aed39ca9359058328d714f24162be46371544
---

# [GUIStyle](GUIStyle.md).font

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public Font font;
```

### Description

The font to use for rendering. If null, the default font for the current [GUISkin](GUISkin.md) is used instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints name of the font that button is using.

    void OnGUI()
    {
        Debug.Log("Font name: " + GUI.skin.button.font.name);
    }
}
```
