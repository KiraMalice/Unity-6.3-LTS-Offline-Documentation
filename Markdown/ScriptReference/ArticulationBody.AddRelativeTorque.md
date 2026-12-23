---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.AddRelativeTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.AddRelativeTorque.html"
source_sha256: 1e0bedd0ded9490667711085c460d4f694bb389ce3aa69c5d94181624435c737
---

# [ArticulationBody](ArticulationBody.md).AddRelativeTorque

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void AddRelativeTorque(Vector3 torque,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| torque | The torque vector in local coordinates. |
| mode | The type of torque to apply. |

### Description

Applies a `torque` to the articulation body, relative to its local coordinate system.

You can only apply a torque to an active ArticulationBody. If a GameObject is inactive, AddRelativeTorque has no effect.  
  
[ForceMode.Force](ForceMode.Force.md) and [ForceMode.Acceleration](ForceMode.Acceleration.md) modes modify the Angular Velocity Per Second accumulator and [ForceMode.Impulse](ForceMode.Impulse.md) and [ForceMode.VelocityChange](ForceMode.VelocityChange.md) modify the Angular Velocity Per Step accumulator. Mixing these 2 groups of ForceModes doesn't work for Articulation Bodies and will result in only the Angular Velocity Per Second accumulator being applied.  
  
For more information on how ForceMode affects angular velocity, see [Rigidbody.AddTorque](Rigidbody.AddTorque.md).  
  
Applying a torque to an ArticulationBody wakes up that body. If the torque size is zero then the ArticulationBody does not wake up.
  
Unit of measurement - Nm (newton-meters).  
  
Additional resources: [AddTorque](ArticulationBody.AddTorque.md), [AddRelativeForce](ArticulationBody.AddRelativeForce.md).

```csharp
// Rotate an object around its Y (upward) axis in response to
// left/right controls.
using UnityEngine;
using UnityEngine.InputSystem;

public class ExampleClass : MonoBehaviour
{
    public float torque = 10f;
    public ArticulationBody ab;

    void FixedUpdate()
    {
        float turnInput = Keyboard.current.spaceKey.isPressed ? 1f : 0f;
                        
        // Apply torque in physics loop
        ab.AddRelativeTorque(Vector3.up * torque * turnInput * Time.fixedDeltaTime);
    }
}
```
