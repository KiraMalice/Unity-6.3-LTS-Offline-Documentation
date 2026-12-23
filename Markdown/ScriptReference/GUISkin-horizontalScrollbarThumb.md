---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalScrollbarThumb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalScrollbarThumb.html"
source_sha256: 2b7f3c3f679525830a091dc95e76d0a2111fd5205b010599ff8215b1b0850740
---

# [GUISkin](GUISkin.md).horizontalScrollbarThumb

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalScrollbarThumb;
```

### Description

Style used by default for the thumb that is dragged in [GUI.HorizontalScrollbar](GUI.HorizontalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the horizontal scrollbar thumb of the current GUISkin
    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.horizontalScrollbarThumb = style;
        hSbarValue = GUILayout.HorizontalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
