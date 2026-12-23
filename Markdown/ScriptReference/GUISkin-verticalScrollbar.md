---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalScrollbar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalScrollbar.html"
source_sha256: e1fd6358413ce10e5058d6969c0c32a1d3883f2a7aa35fa8d80f8404d27839bb
---

# [GUISkin](GUISkin.md).verticalScrollbar

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalScrollbar;
```

### Description

Style used by default for the background part of [GUI.VerticalScrollbar](GUI.VerticalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the default background of the
    // vertical scrollbar of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalScrollbar = style;
        hSbarValue = GUILayout.VerticalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
