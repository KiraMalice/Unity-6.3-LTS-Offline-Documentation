---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.AngleAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.AngleAxis.html"
source_sha256: 6de2bec5706ef5744b0ec9586edb1860ecaad7131ee81225b17f6f058a6623b2
---

# [Quaternion](Quaternion.md).AngleAxis

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion AngleAxis(float angle,
Vector3 axis);
```

### Description

Creates a rotation which rotates `angle` degrees around `axis`.

The rotation is counter-clockwise when looking from the origin along the axis of rotation. For more information, refer to [Rotation and Orientation in Unity](../Manual/QuaternionAndEulerRotationsInUnity.md). The magnitude of the axis parameter is not applied.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Sets the transform's current rotation to a new rotation that rotates 30 degrees around the y-axis(Vector3.up)
        transform.rotation = Quaternion.AngleAxis(30, Vector3.up);
    }
}
```
