---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalScrollbarRightButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalScrollbarRightButton.html"
source_sha256: b1c8bad15b481c16dacd6b221cf4a212e9f413442df0693cc62d13146ff2b9ce
---

# [GUISkin](GUISkin.md).horizontalScrollbarRightButton

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalScrollbarRightButton;
```

### Description

Style used by default for the right button on [GUI.HorizontalScrollbar](GUI.HorizontalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the horizontal scrollbar
    // left button of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.horizontalScrollbarRightButton = style;
        hSbarValue = GUILayout.HorizontalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
