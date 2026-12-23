---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color.RGBToHSV.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color.RGBToHSV.html"
source_sha256: 9f2fb33026471d178775c03116fd470cdb41cf1d264b6eb7b11c5ed6a0a6f742
---

# [Color](Color.md).RGBToHSV

## Declaration

```csharp
public static void RGBToHSV(Color rgbColor,
out float H,
out float S,
out float V);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rgbColor | An input color. |
| H | Output variable for hue. |
| S | Output variable for saturation. |
| V | Output variable for value. |

### Description

Calculates the hue, saturation and value of an RGB input color.

The H, S, and V are output in the range 0.0 to 1.0.

```csharp
using UnityEngine;

// Display an RGBA as an HSV

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        float H, S, V;

        Color.RGBToHSV(new Color(0.9f, 0.7f, 0.1f, 1.0F), out H, out S, out V);
        Debug.Log("H: " + H + " S: " + S + " V: " + V);
    }
}
```
