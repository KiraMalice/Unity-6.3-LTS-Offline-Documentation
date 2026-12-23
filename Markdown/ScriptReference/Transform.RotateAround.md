---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.RotateAround.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.RotateAround.html"
source_sha256: 239a641dea128bc13497683e520e8875ced24800cc8e5a681c5496084d0eadaa
---

# [Transform](Transform.md).RotateAround

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void RotateAround(Vector3 point,
Vector3 axis,
float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The world-space point to rotate the target object around. |
| axis | The world-space axis to rotate the target object around. This vector does not need to be unit length. |
| angle | The angle to rotate, provided in degrees. |

### Description

Rotates the transform about `axis` passing through `point` in world coordinates by `angle` degrees.

This modifies both the position and the rotation of the transform, but will not affect its scale.  
  
If the provided axis's magnitude is too close to zero, the function returns without performing any rotation.  
  
For more information on Rotation in Unity, see [Rotation and Orientation in Unity](../Manual/QuaternionAndEulerRotationsInUnity.md).  
  
Additional resources: [Transform.Rotate](Transform.Rotate.md).

```csharp
using UnityEngine;

//Attach this script to a GameObject to rotate around the target position.
public class Example : MonoBehaviour
{
    //Assign a GameObject in the Inspector to rotate around
    public GameObject target;

    void Update()
    {
        // Spin the object around the target at 20 degrees/second.
        transform.RotateAround(target.transform.position, Vector3.up, 20 * Time.deltaTime);
    }
}
```
