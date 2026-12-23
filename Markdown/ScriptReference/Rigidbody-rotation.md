---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-rotation.html"
source_sha256: c48050a651dfde5dc425889248ce94dec63d9d6ec2d1791d475b4dd6d9154c49
---

# [Rigidbody](Rigidbody.md).rotation

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Quaternion rotation;
```

### Description

The rotation of the Rigidbody.

Use Rigidbody.rotation to get and set the rotation of a Rigidbody using the physics engine.  
  
Changing the rotation of a Rigidbody using Rigidbody.rotation updates the Transform after the next physics simulation step. This is faster than updating the rotation using Transform.rotation, as Transform.rotation causes all attached Colliders to recalculate their rotation relative to the Rigidbody, whereas Rigidbody.rotation sets the values directly to the physics system.  
  
If you want to continuously rotate a rigidbody use [MoveRotation](Rigidbody.MoveRotation.md) instead, which takes interpolation into account.  
  
**Note:** [rotation](Rigidbody-rotation.md) is world-space.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Set a custom rotation: 45 degrees around the Y-axis
        GetComponent<Rigidbody>().rotation = Quaternion.Euler(0, 45, 0);
    }
}
```
