---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.AddForceAtPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.AddForceAtPosition.html"
source_sha256: ca61bb8ab5c9332154052a1295c36f2f821728b37318f892f6a342d9fb3c1400
---

# [ArticulationBody](ArticulationBody.md).AddForceAtPosition

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void AddForceAtPosition(Vector3 force,
Vector3 position,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force vector in world coordinates. |
| position | A position in world coordinates. |
| mode | The type of force to apply. |

### Description

Applies a `force` at a specific `position`, resulting in applying a torque and force on the object.

For realistic effects, `position` should be approximately in the range of the surface of the Articulation Body.
This is ideal for simulating explosions. To create realistic explosions, apply forces over several frames instead of just one.
Note that when `position` is far away from the center of the Articulation Body, the applied torque will be unrealistically large.  
  
You can only apply a force to an active ArticulationBody. If a GameObject is inactive, AddForceAtPosition has no effect.  
  
[ForceMode.Force](ForceMode.Force.md) mode modifies the Linear Velocity Per Second and Angular Velicity Per Second accumulators and [ForceMode.Impulse](ForceMode.Impulse.md) mode modifies the Linear Velocity Per Step and Angular Velocity Per Step accumulators. Mixing these 2 ForceModes doesn't work for Articulation Bodies and will result in only the Linear Velocity Per Second accumulator being applied.  
  
For more information on how ForceMode affects velocity, see [Rigidbody.AddForce](Rigidbody.AddForce.md).  
  
Applying a force to an ArticulationBody wakes up that body. If the force size is zero then the ArticulationBody does not wake up.
  
Unit of measurement - N (newtons).  
  
**This method does not support** [ForceMode.Acceleration](ForceMode.Acceleration.md) **and** [ForceMode.VelocityChange](ForceMode.VelocityChange.md)**.**  
  
Additional resources: [AddForce](ArticulationBody.AddForce.md), [AddRelativeForce](ArticulationBody.AddRelativeForce.md), [AddTorque](ArticulationBody.AddTorque.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void ApplyForce(ArticulationBody body)
    {
        Vector3 direction = body.transform.position - transform.position;
        body.AddForceAtPosition(direction.normalized, transform.position);
    }
}
```
