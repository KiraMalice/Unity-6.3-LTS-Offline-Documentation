---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalScrollbarLeftButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalScrollbarLeftButton.html"
source_sha256: 250e0257414915862c3ca9dbe59633af125a08077dd596dd692b51b744bb8236
---

# [GUISkin](GUISkin.md).horizontalScrollbarLeftButton

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalScrollbarLeftButton;
```

### Description

Style used by default for the left button on [GUI.HorizontalScrollbar](GUI.HorizontalScrollbar.md) controls.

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
        GUI.skin.horizontalScrollbarLeftButton = style;
        hSbarValue = GUILayout.HorizontalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
