---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-horizontalSliderThumb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-horizontalSliderThumb.html"
source_sha256: adba3981d47ea54627014207bd31a0801be5a231d089243fd4edfbfa1ad2864c
---

# [GUISkin](GUISkin.md).horizontalSliderThumb

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle horizontalSliderThumb;
```

### Description

Style used by default for the thumb that is dragged in [GUI.HorizontalSlider](GUI.HorizontalSlider.md) controls.

The padding property is used to determine the size of the thumb.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the horizontal slider style of the current GUISkin

    float hSliderValue = 0.0f;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.horizontalSliderThumb = style;
        hSliderValue = GUILayout.HorizontalSlider(hSliderValue, 0.0f, 10.0f);
    }
}
```
