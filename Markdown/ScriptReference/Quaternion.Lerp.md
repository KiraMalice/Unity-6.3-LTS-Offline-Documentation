---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Lerp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Lerp.html"
source_sha256: 11021f17ff093a8c9915aef81b159cf68fc0e4cc79a7be0b342532cb2c3ea6d6
---

# [Quaternion](Quaternion.md).Lerp

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion Lerp(Quaternion a,
Quaternion b,
float t);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | Start unit quaternion value, returned when t = 0. |
| b | End unit quaternion value, returned when t = 1. |
| t | Interpolation ratio. The value is clamped to the range [0, 1]. |

### Returns

**Quaternion**
A unit quaternion interpolated between quaternions `a` and `b`.

### Description

Interpolates between `a` and `b` by `t` and normalizes the result afterwards.

This is faster than Slerp but the angular velocity will not be constant if the rotations are far apart.

```csharp
// Interpolates rotation between the rotations
// of from and to.
// (Choose from and to not to be the same as
// the object you attach this script to)

using UnityEngine;

public class Example : MonoBehaviour
{
    Transform from;
    Transform to;
    float speed = 0.01f;
    float timeCount = 0.0f;

    void Update()
    {
        transform.rotation = Quaternion.Lerp(from.rotation, to.rotation, timeCount * speed);
        timeCount = timeCount + Time.deltaTime;
    }
}
```

Additional resources: [Slerp](Quaternion.Slerp.md). [LerpUnclamped](Quaternion.LerpUnclamped.md).
