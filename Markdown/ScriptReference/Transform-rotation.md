---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-rotation.html"
source_sha256: 1e4202b1c0e87c2dbb3166cab2ca28f2b51158f6a94f86afb90f84bfafdeed6c
---

# [Transform](Transform.md).rotation

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Quaternion rotation;
```

### Description

A [Quaternion](Quaternion.md) that stores the rotation of the Transform in world space.

[Transform.rotation](Transform-rotation.md) stores a [Quaternion](Quaternion.md). You can use [rotation](Transform-rotation.md) to rotate a GameObject or provide the current rotation. Do not attempt to edit/modify [rotation](Transform-rotation.md). [Transform.rotation](Transform-rotation.md) is less than 180 degrees.  
  
[Transform.rotation](Transform-rotation.md) has no gimbal lock.  
  
To rotate a [Transform](Transform.md), use [Transform.Rotate](Transform.Rotate.md), which uses Euler Angles.  
  
If you want to match values you see in the Inspector, use the [Quaternion.eulerAngles](Quaternion-eulerAngles.md) property on the returned [Quaternion](Quaternion.md).

```csharp
using UnityEngine;

// Transform.rotation example.

// Rotate a GameObject using a Quaternion.
// Tilt the cube using the arrow keys. When the arrow keys are released
// the cube will be rotated back to the center using Slerp.

public class ExampleScript : MonoBehaviour
{
    float smooth = 5.0f;
    float tiltAngle = 60.0f;

    void Update()
    {
        // Smoothly tilts a transform towards a target rotation.
        float tiltAroundZ = Input.GetAxis("Horizontal") * tiltAngle;
        float tiltAroundX = Input.GetAxis("Vertical") * tiltAngle;

        // Rotate the cube by converting the angles into a quaternion.
        Quaternion target = Quaternion.Euler(tiltAroundX, 0, tiltAroundZ);

        // Dampen towards the target rotation
        transform.rotation = Quaternion.Slerp(transform.rotation, target,  Time.deltaTime * smooth);
    }
}
```

In the above example, the [rotation](Transform-rotation.md) is described by a quaternion. For more advice, see [Rotation and Orientation in Unity](../Manual/QuaternionAndEulerRotationsInUnity.md).
