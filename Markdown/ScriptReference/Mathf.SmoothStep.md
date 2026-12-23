---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.SmoothStep.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.SmoothStep.html"
source_sha256: 07c22db2d81d23f93b483f68cd9adf332df13a34299fefe41b04788df9039000
---

# [Mathf](Mathf.md).SmoothStep

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float SmoothStep(float from,
float to,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The start of the range. |
| to | The end of the range. |
| t | The interpolation value between the `from` and `to` range limits. |

### Returns

**float**
The interpolated float result between `from` and `to`.

### Description

Interpolates between `from` and `to` with smoothing at the limits.

This function interpolates between `from` and `to` in a similar way to [Lerp](Mathf.Lerp.md).
However, the interpolation will gradually speed up from the start and slow down toward the end.
This is useful for creating natural-looking animation, fading and other transitions.  
  
The parameter `t` is clamped to the range [0, 1].

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Minimum and maximum values for the transition.
    float minimum = 10.0f;
    float maximum = 20.0f;

    // Time taken for the transition.
    float duration = 5.0f;

    float startTime;

    void Start()
    {
        // Make a note of the time the script started.
        startTime = Time.time;
    }

    void Update()
    {
        // Calculate the fraction of the total duration that has passed.
        float t = (Time.time - startTime) / duration;
        transform.position = new Vector3(Mathf.SmoothStep(minimum, maximum, t), 0, 0);
    }
}
```
