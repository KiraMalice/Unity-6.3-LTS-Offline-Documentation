---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.AddTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.AddTorque.html"
source_sha256: 000b1af4925fecf99ed828d9e50d2b2d9d423e92420d456d59d9c7a7ebb439b9
---

# [ArticulationBody](ArticulationBody.md).AddTorque

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void AddTorque(Vector3 torque,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| torque | The torque to apply. |
| mode | The type of torque to apply. |

### Description

Add torque to the articulation body.

You can only apply a torque to an active ArticulationBody. If a GameObject is inactive, AddTorque has no effect.  
  
[ForceMode.Force](ForceMode.Force.md) and [ForceMode.Acceleration](ForceMode.Acceleration.md) modes modify the Angular Velocity Per Second accumulator and [ForceMode.Impulse](ForceMode.Impulse.md) and [ForceMode.VelocityChange](ForceMode.VelocityChange.md) modify the Angular Velocity Per Step accumulator. Mixing these 2 groups of ForceModes doesn't work for Articulation Bodies and will result in only the Angular Velocity Per Second accumulator being applied.  
  
For more information on how ForceMode affects angular velocity, see [Rigidbody.AddTorque](Rigidbody.AddTorque.md).  
  
Applying a torque to an ArticulationBody wakes up that body. If the torque size is zero then the ArticulationBody does not wake up.
  
Unit of measurement - Nm (Newtonmeters).  
  
Additional resources: [AddRelativeTorque](ArticulationBody.AddRelativeTorque.md), [AddForce](ArticulationBody.AddForce.md).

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
        ab.AddTorque(Vector3.up * torque * turnInput * Time.fixedDeltaTime);
    }
}
```
