---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.LerpAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.LerpAngle.html"
source_sha256: f59de51ea2f121b64e057704e045c26eaff28cd09c84ea5b59f2a50d9c42770a
---

# [Mathf](Mathf.md).LerpAngle

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float LerpAngle(float a,
float b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The start angle. A float expressed in degrees. |
| b | The end angle. A float expressed in degrees. |
| t | The interpolation value between the start and end angles. This value is clamped to the range [0, 1]. |

### Returns

**float**
Returns the interpolated float result between angle `a` and angle `b`, based on the interpolation value `t`.

### Description

Same as [Lerp](Mathf.Lerp.md) but makes sure the values interpolate correctly when they wrap around 360 degrees.

This method returns the shortest path between the specified angles. This method wraps around values that are outside the range [-180, 180]. For example, LerpAngle(1.0f, 190.0f, 1.0f) returns -170.0f. To find the longest path use [Lerp](Mathf.Lerp.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    float minAngle = 0.0f;
    float maxAngle = 90.0f;

    void Update()
    {
        float angle = Mathf.LerpAngle(minAngle, maxAngle, Time.time);
        transform.eulerAngles = new Vector3(0, angle, 0);
    }
}
```

Additional resources: [Lerp](Mathf.Lerp.md).
