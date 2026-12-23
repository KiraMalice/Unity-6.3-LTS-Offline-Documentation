---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.AddRelativeForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.AddRelativeForce.html"
source_sha256: a4dacef34f5ed649fbf284fd42391f46ec4c90f075a35764b992812463fb5370
---

# [ArticulationBody](ArticulationBody.md).AddRelativeForce

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void AddRelativeForce(Vector3 force,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force vector in local coordinates. |
| mode | The type of force to apply. |

### Description

Applies a `force` to the Articulation Body, relative to its local coordinate system.

You can only apply a force to an active ArticulationBody. If a GameObject is inactive, AddRelativeForce has no effect.  
  
[ForceMode.Force](ForceMode.Force.md) and [ForceMode.Acceleration](ForceMode.Acceleration.md) modes modify the Linear Velocity Per Second accumulator and [ForceMode.Impulse](ForceMode.Impulse.md) and [ForceMode.VelocityChange](ForceMode.VelocityChange.md) modify the Linear Velocity Per Step accumulator. Mixing these 2 groups of ForceModes doesn't work for Articulation Bodies and will result in only the Linear Velocity Per Second accumulator being applied.  
  
For more information on how ForceMode affects velocity, see [Rigidbody.AddForce](Rigidbody.AddForce.md).  
  
Applying a force to an ArticulationBody wakes up that body. If the force size is zero then the ArticulationBody does not wake up.
  
Unit of measurement - N (newtons).  
  
 Additional resources: [AddForce](ArticulationBody.AddForce.md), [AddForceAtPosition](ArticulationBody.AddForceAtPosition.md), [AddRelativeTorque](ArticulationBody.AddRelativeTorque.md).

```csharp
using UnityEngine;
using System.Collections;

// Add a thrust force to push an object in its current forward
// direction (to simulate a rocket motor, say).
public class ExampleClass : MonoBehaviour
{
    public float thrust;
    public ArticulationBody ab;
    void Start()
    {
        ab = GetComponent<ArticulationBody>();
    }

    void FixedUpdate()
    {
        ab.AddRelativeForce(Vector3.forward * thrust);
    }
}
```
