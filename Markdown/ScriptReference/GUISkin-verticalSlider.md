---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalSlider.html"
source_sha256: 65f7f59e3fed69922324cbebedac74d585e544fc72ff10689915342ed325f879
---

# [GUISkin](GUISkin.md).verticalSlider

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalSlider;
```

### Description

Style used by default for the background part of [GUI.VerticalSlider](GUI.VerticalSlider.md) controls.

The padding property is used to determine the size of the area the thumb can be dragged within.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the vertical slider style of the current GUISkin

    float vSliderValue = 0.0f;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalSlider = style;
        vSliderValue = GUILayout.VerticalSlider(vSliderValue, 10.0f, 0.0f);
    }
}
```
