---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalSlider.html"
source_sha256: 4d965c693f94455667625275f22eccb86bd5b1faac2e857cc98ca603013062c0
---

# [GUISkin](GUISkin.md).horizontalSlider

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalSlider;
```

### Description

Style used by default for the background part of [GUI.HorizontalSlider](GUI.HorizontalSlider.md) controls.

The padding property is used to determine the size of the area the thumb can be dragged within.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the horizontal slider style of the current GUISkin

    float hSliderValue = 0.0f;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.horizontalSlider = style;
        hSliderValue = GUILayout.HorizontalSlider(hSliderValue, 0.0f, 10.0f);
    }
}
```
