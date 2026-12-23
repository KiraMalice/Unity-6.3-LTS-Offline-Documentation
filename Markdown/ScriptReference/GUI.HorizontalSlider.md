---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.HorizontalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.HorizontalSlider.html"
source_sha256: 479343ba2c466534145117dfda0b4e35d01dba77476076aa8d1c281fb8dc1ca4
---

# [GUI](GUI.md).HorizontalSlider

## Declaration

```csharp
public static float HorizontalSlider(Rect position,
float value,
float leftValue,
float rightValue);
```

## Declaration

```csharp
public static float HorizontalSlider(Rect position,
float value,
float leftValue,
float rightValue,
GUIStyle slider,
GUIStyle thumb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the slider. |
| value | The value the slider shows. This determines the position of the draggable thumb. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |
| slider | The [GUIStyle](GUIStyle.md) to use for displaying the dragging area. If left out, the `horizontalSlider` style from the current [GUISkin](GUISkin.md) is used. |
| thumb | The [GUIStyle](GUIStyle.md) to use for displaying draggable thumb. If left out, the `horizontalSliderThumb` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**float**
The value that has been set by the user.

### Description

A horizontal slider the user can drag to change a value between a min and a max.

```csharp
// Draws a horizontal slider control that goes from 0 to 10.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float hSliderValue = 0.0F;

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 25, 100, 30), hSliderValue, 0.0F, 10.0F);
    }
}
```
