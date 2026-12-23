---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.AddForceAtPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.AddForceAtPosition.html"
source_sha256: 9af3e8e1079bc041105182f7da40275821be298ef271f0ccc70b200a19d5e91b
---

# [Rigidbody](Rigidbody.md).AddForceAtPosition

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void AddForceAtPosition(Vector3 force,
Vector3 position,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | Force vector in world coordinates. |
| position | Position in world coordinates. |

### Description

Applies `force` at `position`. As a result this will apply a torque and force on the object.

For realistic effects `position` should be approximately in the range of the surface of the rigidbody.
This is most commonly used for explosions. When applying explosions it is best to apply forces over several frames instead of just one.
Note that when `position` is far away from the center of the rigidbody the applied torque will be unrealistically large.  
  
Force can be applied only to an active rigidbody. If a GameObject is inactive, AddForceAtPosition has no effect.  
  
Wakes up the Rigidbody by default. If the force size is zero then the Rigidbody will not be woken up.  
  
For more information on how ForceMode affects velocity, see [Rigidbody.AddForce](Rigidbody.AddForce.md).  
  
Note: If you are using `ForceMode.Acceleration` or `ForceMode.VelocityChange`, the force applied by `AddForceAtPosition` is scaled by the world-space inertia tensor matrix.  
  
Additional resources: [AddForce](Rigidbody.AddForce.md), [AddRelativeForce](Rigidbody.AddRelativeForce.md), [AddTorque](Rigidbody.AddTorque.md), [inertiaTensor](Rigidbody-inertiaTensor.md)

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void ApplyForce(Rigidbody body)
    {
        Vector3 direction = body.transform.position - transform.position;
        body.AddForceAtPosition(direction.normalized, transform.position);
    }
}
```
