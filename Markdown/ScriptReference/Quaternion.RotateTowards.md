---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.RotateTowards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.RotateTowards.html"
source_sha256: dc67cafedc95beed0f35dc5854eb76a27b4c726149b038584780bbf08a478da7
---

# [Quaternion](Quaternion.md).RotateTowards

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion RotateTowards(Quaternion from,
Quaternion to,
float maxDegreesDelta);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | The unit quaternion to be aligned with `to`. |
| to | The target unit quaternion. |
| maxDegreesDelta | The maximum angle in degrees allowed for this rotation. |

### Returns

**Quaternion**
A unit quaternion rotated towards `to` by an angular step of `maxDegreesDelta`.

### Description

Rotates a rotation `from` towards `to`.

The `from` quaternion is rotated towards `to` by an angular step of `maxDegreesDelta`. The rotation will not overshoot the `to` quaternion.
Negative values of `maxDegreesDelta` moves away from `to` until the rotation
is exactly the opposite direction.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // The object whose rotation we want to match.
    public Transform target;

    // Angular speed in degrees per sec.
    public float speed = 1.0f;

    void Update()
    {
        // The step size is equal to speed times frame time.
        var step = speed * Time.deltaTime;

        // Rotate our transform a step closer to the target's.
        transform.rotation = Quaternion.RotateTowards(transform.rotation, target.rotation, step);
    }
}
```
