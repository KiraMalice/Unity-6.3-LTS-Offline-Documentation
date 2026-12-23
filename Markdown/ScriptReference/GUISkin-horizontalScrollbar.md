---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalScrollbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalScrollbar.html"
source_sha256: 4e1c9f31b08116a4d8f6087d7d909fd26f932f0de078ca43f75267fbbe497d8b
---

# [GUISkin](GUISkin.md).horizontalScrollbar

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalScrollbar;
```

### Description

Style used by default for the background part of [GUI.HorizontalScrollbar](GUI.HorizontalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the default background of the
    // horizontal scrollbar of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.horizontalScrollbar = style;
        hSbarValue = GUILayout.HorizontalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
