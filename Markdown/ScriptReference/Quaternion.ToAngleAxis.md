---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.ToAngleAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.ToAngleAxis.html"
source_sha256: 4589b7af27b8d2a011478e11cb41132acdacceba0a3f508c96e52f679167bcd6
---

# [Quaternion](Quaternion.md).ToAngleAxis

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public void ToAngleAxis(out float angle,
out Vector3 axis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The rotation angle in degrees. The value is in the range [0, 360]. |
| axis | The axis of rotation as a normalized `Vector3`. If the quaternion represents no rotation, the axis defaults to `Vector3.right`. |

### Description

Converts a rotation to angle-axis representation.

This method decomposes the quaternion into an angle (in degrees) and a unit vector representing the axis of rotation. Normalize the quaternion before calling this method, otherwise Unity throws an exception.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Extracts the angle - axis from euler angle rotation
        Quaternion rotation = Quaternion.Euler(0, 90, 0);
        rotation.ToAngleAxis(out float angle, out Vector3 axis);
        // angle is 90
        // axis is (0, 1, 0)

        // Extracts the angle - axis rotation from the transform rotation
        float transformRotationAngle = 0.0f;
        Vector3 transformRotationAxis = Vector3.zero;
        transform.rotation.ToAngleAxis(out transformRotationAngle, out transformRotationAxis);
    }
}
```
