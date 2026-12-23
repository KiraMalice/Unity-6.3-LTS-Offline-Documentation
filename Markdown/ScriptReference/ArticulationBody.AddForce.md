---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.AddForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.AddForce.html"
source_sha256: 1091e881fdc8766b012db3ab67d4d9047467c1612d7815703c295037129e5b92
---

# [ArticulationBody](ArticulationBody.md).AddForce

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void AddForce(Vector3 force,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force vector to apply. |
| mode | The type of force to apply. |

### Description

Applies a force to the [ArticulationBody](ArticulationBody.md).

Note that the force accumulates over the duration of a simulation frame. It is only physically applied to the articulation body during the simulation step, after [FixedUpdate](PlayerLoop.FixedUpdate.md) has been called to scripts. Specifying the [ForceMode](ForceMode.md) `mode` allows the type of force to be changed to an Acceleration, Impulse or Velocity Change.  
  
You can only apply a force to an active ArticulationBody. If a GameObject is inactive, AddForce has no effect. Also, the ArticulationBody must be movable (cannot be immovable).  
  
[ForceMode.Force](ForceMode.Force.md) and [ForceMode.Acceleration](ForceMode.Acceleration.md) modes modify the Linear Velocity Per Second accumulator and [ForceMode.Impulse](ForceMode.Impulse.md) and [ForceMode.VelocityChange](ForceMode.VelocityChange.md) modify the Linear Velocity Per Step accumulator. Mixing these 2 groups of ForceModes doesn't work for Articulation Bodies and will result in only the Linear Velocity Per Second accumulator being applied.  
  
For more information on how ForceMode affects velocity, see [Rigidbody.AddForce](Rigidbody.AddForce.md).  
  
By default the ArticulationBody's state is set to awake when a force is applied, unless the force is [Vector3.zero](Vector3-zero.md).
  
Unit of measurement - N (newtons).  
  
Additional resources: [AddForceAtPosition](ArticulationBody.AddForceAtPosition.md), [AddRelativeForce](ArticulationBody.AddRelativeForce.md), [AddTorque](ArticulationBody.AddTorque.md).  
  
This example applies a forward force to the GameObject's ArticulationBody.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;
                        
public class Example : MonoBehaviour
{
    ArticulationBody m_ArticulationBody;
    public float m_Thrust = 20f;

    void Start()
    {
        //Fetch the ArticulationBody from the GameObject with this script attached
        m_ArticulationBody = GetComponent<ArticulationBody>();
    }

    void FixedUpdate()
    {
        if (Keyboard.current.spaceKey.isPressed)
        {
            //Apply a force to this ArticulationBody in the direction of this GameObject's up-axis
            m_ArticulationBody.AddForce(transform.up * m_Thrust);
        }
    }
}
```
