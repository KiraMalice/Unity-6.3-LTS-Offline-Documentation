---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalScrollbarThumb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalScrollbarThumb.html"
source_sha256: 2bfdd232099dd37f57a89b5674a03ab79bfa972dfa5a5f0ce22a9d242503f534
---

# [GUISkin](GUISkin.md).verticalScrollbarThumb

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalScrollbarThumb;
```

### Description

Style used by default for the thumb that is dragged in [GUI.VerticalScrollbar](GUI.VerticalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the vertical scrollbar thumb of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalScrollbarThumb = style;
        hSbarValue = GUILayout.VerticalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
