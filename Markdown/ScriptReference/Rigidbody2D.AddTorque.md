---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddTorque.html"
source_sha256: f5b6dce98d729262ef574fd24b3f0e5eece2dba3a00a0dd6721471a47da92020
---

# [Rigidbody2D](Rigidbody2D.md).AddTorque

## Declaration

```csharp
public void AddTorque(float torque,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| torque | Torque to apply. |
| mode | The force mode to use. |

### Description

Apply a torque at the rigidbody's centre of mass.

Applying torque to the [Rigidbody2D](Rigidbody2D.md) changes the [angularVelocity](Rigidbody2D-angularVelocity.md) only. This change is scaled (divided) by the rotational [inertia](Rigidbody2D-inertia.md). Therefore, a larger [inertia](Rigidbody2D-inertia.md) results in smaller changes to [angularVelocity](Rigidbody2D-angularVelocity.md), and a smaller [inertia](Rigidbody2D-inertia.md) results in larger changes to [angularVelocity](Rigidbody2D-angularVelocity.md).  
  
When applying torque either as a force or an impulse, you can use any value to get the required change in [angularVelocity](Rigidbody2D-angularVelocity.md). However, if you require a specific change in degrees, then you must first convert the `torque` value into radians by multiplying with [Mathf.Deg2Rad](Mathf.Deg2Rad.md) then multiplying by the [inertia](Rigidbody2D-inertia.md).  
  
The following example demonstrates this as an impulse:  
  
Additional resources: [AddForce](Rigidbody2D.AddForce.md), [AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md).

```csharp
using UnityEngine;

public class TorqueRotationExample : MonoBehaviour
{
    // Add an impulse which produces a change in angular velocity (specified in degrees).
    public void AddTorqueImpulse(float angularChangeInDegrees)
    {
        var body = GetComponent<Rigidbody2D>();
        var impulse = (angularChangeInDegrees * Mathf.Deg2Rad) * body.inertia;

        body.AddTorque(impulse, ForceMode2D.Impulse);
    }
}
```
