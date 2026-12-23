---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random.ColorHSV.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random.ColorHSV.html"
source_sha256: 80504108cd2697b7a2e894fc92ef6d673e5038b630167ebc4d254396d67de371
---

# [Random](Random.md).ColorHSV

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Color ColorHSV();
```

## Declaration

```csharp
public static Color ColorHSV(float hueMin,
float hueMax);
```

## Declaration

```csharp
public static Color ColorHSV(float hueMin,
float hueMax,
float saturationMin,
float saturationMax);
```

## Declaration

```csharp
public static Color ColorHSV(float hueMin,
float hueMax,
float saturationMin,
float saturationMax,
float valueMin,
float valueMax);
```

## Declaration

```csharp
public static Color ColorHSV(float hueMin,
float hueMax,
float saturationMin,
float saturationMax,
float valueMin,
float valueMax,
float alphaMin,
float alphaMax);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hueMin | Minimum hue [0..1]. |
| hueMax | Maximum hue [0..1]. |
| saturationMin | Minimum saturation [0..1]. |
| saturationMax | Maximum saturation [0..1]. |
| valueMin | Minimum value [0..1]. |
| valueMax | Maximum value [0..1]. |
| alphaMin | Minimum alpha [0..1]. |
| alphaMax | Maximum alpha [0..1]. |

### Returns

**Color**
A random color with HSV and alpha values in the (inclusive) input ranges. Values for each component are derived via linear interpolation of [value](Random-value.md).

### Description

Generates a random color from HSV and alpha ranges.

```csharp
using UnityEngine;

public class ColorOnClick : MonoBehaviour
{
    void OnMouseDown()
    {
        // Pick a random, saturated and not-too-dark color
        GetComponent<Renderer>().material.color = Random.ColorHSV(0f, 1f, 1f, 1f, 0.5f, 1f);
    }
}
```
