---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Angle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Angle.html"
source_sha256: c1eabc658fd7b2c6c45f6cf52d63d97401dc4e01e16bf81cbc798787c77a5b9d
---

# [Quaternion](Quaternion.md).Angle

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static float Angle(Quaternion a,
Quaternion b);
```

### Description

Returns the angle in degrees between two rotations `a` and `b`. The resulting angle ranges from 0 to 180.

Example: Think of two GameObjects (A and B) moving around a third GameObject (C). Lines from C to A and C to B create a triangle which can change over time. The angle between CA and CB is the value [Quaternion.Angle](Quaternion.Angle.md) provides.

```csharp
using UnityEngine;
using System.Collections;

// Calculates the angle (degrees) between
// the rotation of this transform and target.

public class ExampleClass : MonoBehaviour
{
    public Transform target;

    void Update()
    {
        float angle = Quaternion.Angle(transform.rotation, target.rotation);
    }
}
```
