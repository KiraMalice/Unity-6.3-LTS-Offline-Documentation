---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.HorizontalSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.HorizontalSlider.html"
source_sha256: 4fbb58b61a821738896d37f55239fc8b20cb35b7f585be298bfdea4a71c6a734
---

# [GUILayout](GUILayout.md).HorizontalSlider

## Declaration

```csharp
public static float HorizontalSlider(float value,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float HorizontalSlider(float value,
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
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |
| slider | The [GUIStyle](GUIStyle.md) to use for displaying the dragging area. If left out, the `horizontalSlider` style from the current [GUISkin](GUISkin.md) is used. |
| thumb | The [GUIStyle](GUIStyle.md) to use for displaying draggable thumb. If left out, the `horizontalSliderThumb` style from the current [GUISkin](GUISkin.md) is used. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`. |

### Returns

**float**
The value that has been set by the user.

### Description

A horizontal slider the user can drag to change a value between a min and a max.

![](../../StaticFiles/ScriptRefImages/GUILayoutHorizontalSlider.png)
  
*Horizontal slider in the GameView.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    float hSliderValue;

    void OnGUI()
    {
        hSliderValue = GUILayout.HorizontalSlider(hSliderValue, 0.0f, 10.0f);
        GUILayout.Label("This is a text that makes space");
    }
}
```
