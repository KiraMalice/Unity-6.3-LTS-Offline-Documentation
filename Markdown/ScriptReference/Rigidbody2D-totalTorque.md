---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-totalTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-totalTorque.html"
source_sha256: c5c0d138c397e1c03c8cdda3073e3915264468be3ede106001863eeac42a5843
---

# [Rigidbody2D](Rigidbody2D.md).totalTorque

## Declaration

```csharp
public float totalTorque;
```

### Description

The total amount of torque that has been explicitly applied to this [Rigidbody2D](Rigidbody2D.md) since the last physics simulation step.

When adding torque to the [Rigidbody2D](Rigidbody2D.md) using [Rigidbody2D.AddTorque](Rigidbody2D.AddTorque.md) or [Rigidbody2D.AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md) (when force is applied away from the [worldCenterOfMass](Rigidbody2D-worldCenterOfMass.md)) the torque total is summed. When the physics simulation step runs, this total torque is used.  
  
During the next simulation step, the total torque will be time-integrated into the [Rigidbody2D.angularVelocity](Rigidbody2D-angularVelocity.md) then automatically reset to zero.  
  
**NOTE**: Only a [Rigidbody2D](Rigidbody2D.md) with a [Dynamic Body Type](RigidbodyType2D.Dynamic.md) will respond to force or torque. Setting this property on a [Kinematic Body Type](RigidbodyType2D.Kinematic.md) or [Static Body Type](RigidbodyType2D.Static.md) will have no effect.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Fetch the rigidbody.
        var body = GetComponent<Rigidbody2D>();

        // Make the assumption the body has no previous torque applied.
        Assert.AreApproximatelyEqual(0.0f, body.totalTorque, Mathf.Epsilon);

        // Initialize a torque.
        var torque = 5f;

        // Add the torque.
        body.AddTorque(torque);

        // The total torque should be what we just added.
        Assert.AreApproximatelyEqual(torque, body.totalTorque, Mathf.Epsilon);

        // Add the same torque again.
        body.AddTorque(torque);

        // The total torque should still be what we've added.
        Assert.AreEqual(torque * 2f, body.totalTorque);

        // We can reset any torque that has been applied since the last simulation step.
        body.totalTorque = 0f;
    }
}
```
