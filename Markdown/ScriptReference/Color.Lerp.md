---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color.Lerp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color.Lerp.html"
source_sha256: 432839175cf19a40a32b43d06eed21b47b98a740d6da47179e34ee1b00835cfe
---

# [Color](Color.md).Lerp

## Declaration

```csharp
public static Color Lerp(Color a,
Color b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The start color, returned when t = 0. |
| b | The end color, returned when t = 1. |
| t | The interpolation ratio. Will be clamped to the range [0; 1]. |

### Returns

**Color**
The color resulting from linear interpolation between `a` and `b`.

### Description

Linearly interpolates between colors `a` and `b` using the interpolation ratio `t`.

`t` is clamped to be between 0 and 1. When `t` is 0, the function returns `a`. When `t` is 1, the function returns `b`.  
  
The code sample sets the color of a GameObject's material to a value between white and black, based on the amount of time that has elapsed.

```csharp
using UnityEngine;

public class ColorLerp : MonoBehaviour
{
    Color lerpedColor = Color.white;
    Renderer renderer;

    void Start()
    {
        renderer = GetComponent<Renderer>();
    }

    void Update()
    {
        lerpedColor = Color.Lerp(Color.white, Color.black, Mathf.PingPong(Time.time, 1));
        renderer.material.color = lerpedColor;
    }
}
```

Additional resources: [LerpUnclamped](Color.LerpUnclamped.md).
