---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.MoveTowardsAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.MoveTowardsAngle.html"
source_sha256: 808825d70df1a2ef2011b00f4a4f3c6ebb295c13a9ed7a41f7aaf996244aab65
---

# [Mathf](Mathf.md).MoveTowardsAngle

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float MoveTowardsAngle(float current,
float target,
float maxDelta);
```

### Description

Same as [MoveTowards](Mathf.MoveTowards.md) but makes sure the values interpolate correctly when they wrap around 360 degrees.

Variables `current` and `target` are assumed to be in degrees.
For optimization reasons, negative values of `maxDelta` are not supported and may cause oscillation. To push `current` away from a target angle, add 180 to that angle instead.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    float target = 270.0f;
    float speed = 45.0f;

    void Update()
    {
        float angle = Mathf.MoveTowardsAngle(transform.eulerAngles.y, target, speed * Time.deltaTime);
        transform.eulerAngles = new Vector3(0, angle, 0);
    }
}
```
