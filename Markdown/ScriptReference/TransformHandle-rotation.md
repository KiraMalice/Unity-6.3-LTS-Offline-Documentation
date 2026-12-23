---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-rotation.html"
source_sha256: 8ca90045b43ec9268ef930f06184edb56cb01924ca80135873aec60cda90c306
---

# [TransformHandle](TransformHandle.md).rotation

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Quaternion rotation;
```

### Description

A [Quaternion](Quaternion.md) that stores the rotation of the Transform in world space.

[TransformHandle.rotation](TransformHandle-rotation.md) stores a [Quaternion](Quaternion.md). You can use [rotation](TransformHandle-rotation.md) to rotate a GameObject or provide the current rotation. Do not attempt to edit/modify [rotation](TransformHandle-rotation.md). [TransformHandle.rotation](TransformHandle-rotation.md) is less than 180 degrees.  
  
[TransformHandle.rotation](TransformHandle-rotation.md) has no gimbal lock.  
  
To rotate a [TransformHandle](TransformHandle.md), use [TransformHandle.Rotate](TransformHandle.Rotate.md), which uses Euler Angles.  
  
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

        TransformHandle thisTransformHandle = transformHandle;

        // Dampen towards the target rotation
        thisTransformHandle.rotation = Quaternion.Slerp(thisTransformHandle.rotation, target,  Time.deltaTime * smooth);
    }
}
```

In the above example, the [rotation](TransformHandle-rotation.md) is described by a quaternion. For more advice, see [Rotation and Orientation in Unity](../Manual/QuaternionAndEulerRotationsInUnity.md).
