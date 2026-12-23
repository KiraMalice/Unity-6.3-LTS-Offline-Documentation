---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.VerticalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.VerticalSlider.html"
source_sha256: b1eeb3e1e872c4891f95e09847ccdeb6720d1a83a70ec6a0a41992e3df28347a
---

# [GUILayout](GUILayout.md).VerticalSlider

## Declaration

```csharp
public static float VerticalSlider(float value,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float VerticalSlider(float value,
float leftValue,
float rightValue,
GUIStyle slider,
GUIStyle thumb,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value the slider shows. This determines the position of the draggable thumb. |
| topValue | The value at the top end of the slider. |
| bottomValue | The value at the bottom end of the slider. |
| slider | The [GUIStyle](GUIStyle.md) to use for displaying the dragging area. If left out, the `horizontalSlider` style from the current [GUISkin](GUISkin.md) is used. |
| thumb | The [GUIStyle](GUIStyle.md) to use for displaying draggable thumb. If left out, the `horizontalSliderThumb` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`. |

### Returns

**float**
The value that has been set by the user.

### Description

A vertical slider the user can drag to change a value between a min and a max.

![](../../StaticFiles/ScriptRefImages/GUILayoutVerticalSlider.png)
  
*Vertical slider in the Game View.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a vertical slider control that goes from  10 (top) to 0 (bottom)
    float vSliderValue = 0.0f;

    void OnGUI()
    {
        vSliderValue = GUILayout.VerticalSlider(vSliderValue, 10.0f, 0.0f);
    }
}
```
