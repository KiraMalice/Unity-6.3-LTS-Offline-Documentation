---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-verticalSliderThumb.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-verticalSliderThumb.html"
source_sha256: c468d61e93eb0dc1589c56f66612d0a69217ce83908f71716844dd6facb89ac3
---

# [GUISkin](GUISkin.md).verticalSliderThumb

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle verticalSliderThumb;
```

### Description

Style used by default for the thumb that is dragged in [GUI.VerticalSlider](GUI.VerticalSlider.md) controls.

The padding property is used to determine the size of the thumb.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the vertical slider thumb style of the current GUISkin

    float vSliderValue = 0.0f;
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.verticalSliderThumb = style;
        vSliderValue = GUILayout.VerticalSlider(vSliderValue, 10.0f, 0.0f);
    }
}
```
