---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.VerticalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.VerticalSlider.html"
source_sha256: 26a6a39645af2840805841493d50373777081da3c016f787c9679f07ecc2bbdf
---

# [GUI](GUI.md).VerticalSlider

## Declaration

```csharp
public static float VerticalSlider(Rect position,
float value,
float topValue,
float bottomValue);
```

## Declaration

```csharp
public static float VerticalSlider(Rect position,
float value,
float topValue,
float bottomValue,
GUIStyle slider,
GUIStyle thumb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the slider. |
| value | The value the slider shows. This determines the position of the draggable thumb. |
| topValue | The value at the top end of the slider. |
| bottomValue | The value at the bottom end of the slider. |
| slider | The [GUIStyle](GUIStyle.md) to use for displaying the dragging area. If left out, the `horizontalSlider` style from the current [GUISkin](GUISkin.md) is used. |
| thumb | The [GUIStyle](GUIStyle.md) to use for displaying draggable thumb. If left out, the `horizontalSliderThumb` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**float**
The value that has been set by the user.

### Description

A vertical slider the user can drag to change a value between a min and a max.

```csharp
// Draws a vertical slider control that goes from  10 (top) to 0 (bottom)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float vSliderValue = 0.0f;

    void OnGUI()
    {
        vSliderValue = GUI.VerticalSlider(new Rect(25, 25, 100, 30), vSliderValue, 10.0f, 0.0f);
    }
}
```
