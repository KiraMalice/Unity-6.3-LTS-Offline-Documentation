---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.AddForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.AddForce.html"
source_sha256: 378bef40e4f2935773d534d5f91e95fac16c249d20a83faa6a3af1000146514d
---

# [Rigidbody](Rigidbody.md).AddForce

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void AddForce(Vector3 force,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | Force vector in world coordinates. |
| mode | Type of force to apply. |

### Description

Adds a force to the [Rigidbody](Rigidbody.md).

Force is applied continuously along the direction of the `force` vector. Specifying the [ForceMode](ForceMode.md) `mode` allows the type of force to be changed to an Acceleration, Impulse or Velocity Change.  
  
The effects of the forces applied with this function are accumulated at the time of the call. The physics system applies the effects during the next simulation run (either after [FixedUpdate](PlayerLoop.FixedUpdate.md), or when the script explicitly calls the [Physics.Simulate](Physics.Simulate.md) method).
Because this function has different modes, the physics system only accumulates the resulting velocity change, not the passed force values. Assuming deltaTime (DT) is equal to the simulation step length ([Time.fixedDeltaTime](Time-fixedDeltaTime.md)), and mass is equal to the mass of the Rigidbody the force is being applied to, here is how the velocity change is calculated for all the modes:

- [ForceMode.Force](ForceMode.Force.md): Interprets the input as force (measured in Newtons), and changes the velocity by the value of force \* DT / mass. The effect depends on the simulation step length and the mass of the body.
- [ForceMode.Acceleration](ForceMode.Acceleration.md): Interprets the parameter as acceleration (measured in meters per second squared), and changes the velocity by the value of force \* DT. The effect depends on the simulation step length but doesn't depend on the mass of the body.
- [ForceMode.Impulse](ForceMode.Impulse.md): Interprets the parameter as an impulse (measured in newton-seconds), and changes the velocity by the value of force / mass. The effect depends on the mass of the body but doesn't depend on the simulation step length.
- [ForceMode.VelocityChange](ForceMode.VelocityChange.md): Interprets the parameter as a direct velocity change (measured in meters per second), and changes the velocity by the value of force. The effect doesn't depend on the mass of the body or the simulation step length.

Force can only be applied to an active Rigidbody. If a GameObject is inactive, AddForce has no effect. Also, the Rigidbody cannot be kinematic.  
  
By default the Rigidbody's state is set to awake once a force is applied, unless the force is [Vector3.zero](Vector3-zero.md).  
  
Additional resources: [AddForceAtPosition](Rigidbody.AddForceAtPosition.md), [AddRelativeForce](Rigidbody.AddRelativeForce.md), [AddTorque](Rigidbody.AddTorque.md).  
  
This example applies a forward force to the GameObject's Rigidbody.

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class Example : MonoBehaviour
{
    Rigidbody m_Rigidbody;
    public float m_Thrust = 20f;

    void Start()
    {
        //Fetch the Rigidbody from the GameObject with this script attached
        m_Rigidbody = GetComponent<Rigidbody>();
    }

    void FixedUpdate()
    {
        if (Keyboard.current.spaceKey.isPressed)
        {
            //Apply a force to this Rigidbody in direction of this GameObjects up axis
            m_Rigidbody.AddForce(transform.up * m_Thrust);
        }
    }
}
```

---

## Declaration

```csharp
public void AddForce(float x,
float y,
float z,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Size of force along the world x-axis. |
| y | Size of force along the world y-axis. |
| z | Size of force along the world z-axis. |
| mode | Type of force to apply. |

### Description

Adds a force to the [Rigidbody](Rigidbody.md).

This example applies an Impulse force along the Z axis to the GameObject's Rigidbody.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public float thrust = 1.0f;
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
        rb.AddForce(0, 0, thrust, ForceMode.Impulse);
    }
}
```
