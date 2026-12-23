---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalScrollbarDownButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalScrollbarDownButton.html"
source_sha256: d4a1348c99c12fe0d251fce7d13dbbbb919e424df7311f444be7a78561503a84
---

# [GUISkin](GUISkin.md).verticalScrollbarDownButton

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalScrollbarDownButton;
```

### Description

Style used by default for the down button on [GUI.VerticalScrollbar](GUI.VerticalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the vertical scrollbar
    // down button of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalScrollbarDownButton = style;
        hSbarValue = GUILayout.VerticalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
