---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalScrollbarUpButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalScrollbarUpButton.html"
source_sha256: 3631b7f43b48548a08075468c4a75a1d469e783cc065250cfb321a09a5c4bd09
---

# [GUISkin](GUISkin.md).verticalScrollbarUpButton

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalScrollbarUpButton;
```

### Description

Style used by default for the up button on [GUI.VerticalScrollbar](GUI.VerticalScrollbar.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the vertical scrollbar
    // up button of the current GUISkin

    float hSbarValue;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalScrollbarUpButton = style;
        hSbarValue = GUILayout.VerticalScrollbar(hSbarValue, 1.0f, 0.0f, 10.0f);
    }
}
```
